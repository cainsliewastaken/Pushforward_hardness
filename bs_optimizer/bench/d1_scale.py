#!/usr/bin/env python
"""d1_scale.py -- D1 rev 2.9 (contract active/inbox/2026-12-14_0253_propose-next_active.md,
md5 47f12e6d23eaf3ba08a34174cf138cb1; rev 2.7 + rev 2.8 "Range projection": every projected right-hand side of readout (2) is
solved directly; contract line numbers below are rev 2.7's).  MEASURE-ONLY, one step at saved states.
Real modes run through ./run_d1.sh (clean scoped tree, repro_ok.sh on REPRO_LOG, pinned contract, PROVENANCE UNCHANGED), launched
by node/swarm/run_task.py, which holds the lane lock.

Why (contract L2-6): where does published Muon's one-step decrease differ from SOAP's: the scale (s = 1 against the line optimum, and
whether O4's eta* recovers it) and the operator (how much of the order-1 decrease available from each optimizer's OWN memory its
operator keeps, on block mu).  No reading attributes MF3's end-loss gap (BEST_STEP L191).  1 seed, CE, single problem, preliminary.

Modes (YMODE), in the RUN PLAN order (contract L88-98):
  smoke  login CPU (YDEV=cpu), theta_150 only, cut sizes (YN/YNF/YNA <= 64, CG iterations cut): readout (1) at k = 150 and
         readout (2) at k = 150, every value printed next to the contract's predictions; "SMOKE: not usable".  Pass: D1 SMOKE OK.
  repro  replay 150 -> 160 by bso.muon_build / muon_set_lr from state_00150 on the run's pool; parameters must equal state_00160
         (max |diff| <= 1e-6).  Pass: D1 REPRO OK; else REPLAY DOES NOT REPRODUCE (halt).
  scale  readout (1) at k in {100, 150, 300, 500, 540, 580}, rule (1).  Pass: D1 SCALE OK.
  ehat   readout (2) at k in {150, 500}: per (optimizer, k) 4 quarter solves + 2 full-D record solves; rule (2).  Pass: D1 EHAT OK.
Stop markers (contract L94-97): a non-finite loss at a scored step -> "left R or unclassified" (E10 item 5), plus INVESTIGATE when
that step's eta or s_A <= rho_hat_32/2 (CHARTER L390); a non-finite diagnostic -> INVESTIGATE; a replay mismatch ->
REPLAY DOES NOT REPRODUCE; the run's pool md5 != POOL_MD5 -> POOL MD5 MISMATCH (before any replay or readout; bso.make_pool_at
prints the column-0 line "POOL MD5 MISMATCH: got <md5> want <pin> INVESTIGATE", TF32POOL M2/M4).
Range projection (rev 2.8): P_inf, the limit of the alternating rounds, solved directly (class DirectProj; pair_columns copied from
bench/e9r_rounds.py md5 36cef7cb9dc64849226f6f9b4e9ee940, class Limit's cut and pair solve).  Per right-hand side x = P a must have
|x - lin_proj x|/|a| <= 1e-10 and |nl_null x|/|a| <= 1e-10, else "PROJECTOR RESIDUAL ... INVESTIGATE" and the run halts before any
solve of that (optimizer, k).  The installed 6 rounds enter a record only (|P6 a - x|/|x|), no solved right-hand side.
Exit code 9 on any stop marker.
TF32 (contract rev 2.7 L79-L83): the reference trajectory (POOL = bso.make_pool_at(K, True, pin), replay 150 -> 160, the Muon step inside
muon_step) at TF32 on, the setting that wrote the P6 states; D/A/F and every readout at TF32 off (KG2); one "TF32 <bool> | phase"
line per phase.  YPOOL_MD5 (smoke only) replaces the pinned md5 to exercise the check on CPU, whose draw is not the GPU pool.
Env: YDEV (required, = device used), YOUT (new dir, never overwritten), YMODE, YLOSS=ce, YSEED=5 (required values);
     YN YNF YNA (1024 2048 1024), YCGIT (1000), YSNAPS ("64,250,1000"), YSTATES (mode default).  Imports from this file's directory
     (bench/); the CPU smoke of a staged copy sets PYTHONPATH to bench/ (smoke only, not a RUN line).
Labels: LABEL below.  Every stand-in and truncation is named where it is computed.
"""
import hashlib
import json
import math
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.realpath(__file__))
CONTRACT = "active/inbox/2026-12-14_0253_propose-next_active.md 47f12e6d23eaf3ba08a34174cf138cb1"
POOL_MD5 = "718b0b1ba5c9ac500396aa6699f3d693"                     # contract rev 2.7 L81: md5 of POOL[0] bytes at TF32 on (GPU)
LABEL = "1 seed (5), CE, single problem (synthetic teacher-sequence bench), one step only (BEST_STEP L191; F17), preliminary"
RHO_LABEL = "[truncation: finite K = 32, batch-only] rho_hat_32 by batch k32 (F21/P1's choice): a labelled estimate of the edge of R, never 'inside R'"
DIFF_TRAJ = "same step index on DIFFERENT trajectories (Muon's run and SOAP's F1c run), not shared states"
MEM_LABEL = {"Mu": "m^Mu [stand-in for Theorem 10's conditional-mean g-bar; M-a fixed-beta, not the theory's prior]",
             "SOAP": "m^SOAP [stand-in, M-a]: SOAP's first moment used by call k+1 (a1s3_split m.pt)"}
G_LABEL = "[truncation: CE loss to order 2 in the output change, DESIGN L78] G = Psi^T H_l Psi / N"
BLOCK_LABEL = "[truncation: block restriction, other blocks held fixed] G_mu = P_mu G_D P_mu (Muon's parameter group; Tb's mask)"
ORDER1_LABEL = "[truncation: order 1, R dropped] c2_op and d_m (ESTIMATORS E11; DESIGN O1 stand-in, never the best step)"
CG_LABEL = "CG iterate [truncation: iteration count]; c2 against an inexact solve overstates: c2_hat = c2 D/(D - delta0) (E11.4)"
NONFIN = "non-finite loss at a scored step: left R or unclassified (E10 item 5)"
SEED_D, SEED_F, SEED_A = 31001, 31002, 31021                       # contract L67 (F20's sets)
LATE = (500, 540, 580)                                              # contract L27
RAT_STATES = (150, 500)                                             # contract L34
K_RUN = 600
ARM = {"opt": "muon", "lr0": 0.04, "lr_aux": 0.16}                  # MF3 pair, contract L62 (lr_M 0.04 barely resolved vs 0.02)
SD = os.path.join(os.environ.get("SCRATCH", ""), "hn_logs")
MUON_DIR = "bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16"
MUON_STATES = {100: "f6ff4d4541dc86c50bc30c412d9d4730", 150: "4e756b89169efd6215240e65b97db547",
               160: "3f59d1efd9bd81ec61964ea824f2483c", 300: "d96052fbd0408ca37d5526c644b443b5",
               500: "ee55b7be6bd0414e3ea8f9c3a646ab61", 540: "8347bc1cee487cb0cb4c69e555b2f85c",
               580: "45cbe4f56064a92f7274ef24515122a3"}              # contract L63, L65 (full md5s checked 2026-11-30)
SOAP_FILES = {150: {"theta": ("bso_A1s1a_pilot/tensors/theta_150.pt", "9fd7c9601cce8b81fea396943c7a8da1"),
                    "d": ("bso_A1s1a_pilot/tensors/d_soap.pt", "6c6fbf1ac84672432e815d5111702b1c"),
                    "m": ("bso_A1s3_r1/s150/tensors/m.pt", "e7cdf71f8695a1b43eb35c17bf298d80")},
              500: {"theta": ("bso_A1s3_r1/state500/tensors/theta_500.pt", "abecb63c0f48c130eec4fb0405605ad8"),
                    "d": ("bso_A1s3_r1/state500/tensors/d_soap.pt", "76869d38a2a48430850006cc36e6c4e8"),
                    "m": ("bso_A1s3_r1/s500/tensors/m.pt", "8bdca61b621b917e4f6e72c38776ef9f")}}   # contract L66, D3 rev 3 L25

for _v in ("YDEV", "YOUT", "YMODE"):
    if _v not in os.environ:
        sys.exit("d1_scale.py: %s must be set" % _v)
MODE = os.environ["YMODE"]
if MODE not in ("smoke", "repro", "scale", "ehat"):
    sys.exit("d1_scale.py: YMODE must be smoke|repro|scale|ehat")
if os.environ.get("YLOSS") != "ce" or os.environ.get("YSEED") != "5":
    sys.exit("d1_scale.py: YLOSS=ce and YSEED=5 are required (yardstick_seq reads them at import)")
OUT = os.environ["YOUT"]
if os.path.exists(OUT):
    sys.exit("d1_scale.py: %s exists (never overwritten)" % OUT)
sys.path.insert(0, HERE)
import torch  # noqa: E402
from torch.func import jvp  # noqa: E402
import yardstick_seq as ys  # noqa: E402
import stepgap as sg  # noqa: E402
import series  # noqa: E402
import rootR  # noqa: E402
import bso  # noqa: E402

DEV, F64 = ys.DEV, torch.float64
if os.environ["YDEV"] != DEV:
    sys.exit("d1_scale.py: YDEV=%s but the device picked is %s" % (os.environ["YDEV"], DEV))
E = ys.E
SMOKE = MODE == "smoke"
if os.environ.get("YFORCE_NAN_RHO") and not SMOKE:
    sys.exit("d1_scale.py: YFORCE_NAN_RHO (negative test) is allowed only with YMODE=smoke")
if os.environ.get("YPOOL_MD5") and not SMOKE:
    sys.exit("d1_scale.py: YPOOL_MD5 (smoke test of the pool check) is allowed only with YMODE=smoke")
N = int(E("YN", "32" if SMOKE else "1024"))
NF = int(E("YNF", "32" if SMOKE else "2048"))
NA = int(E("YNA", "32" if SMOKE else "1024"))
CGIT = int(E("YCGIT", "8" if SMOKE else "1000"))
SNAPS = tuple(int(v) for v in E("YSNAPS", "2,4,8" if SMOKE else "64,250,1000").replace(",", " ").split())
if SMOKE and max(N, NF, NA) > 64:
    sys.exit("smoke: YN, YNF, YNA must be <= 64")
if not SMOKE and (N, NF, NA, CGIT) != (1024, 2048, 1024, 1000):
    sys.exit("d1_scale.py: real modes run at the contract's sizes (YN 1024, YNF 2048, YNA 1024, YCGIT 1000)")
if CGIT not in SNAPS:
    sys.exit("YSNAPS must contain YCGIT")
T0 = time.time()
os.makedirs(os.path.join(OUT, "tensors"))
RES = {"contract": CONTRACT, "labels": LABEL, "mode": MODE, "smoke": SMOKE, "complete": False, "flags": [], "stop": [],
       "settings": {"YN": N, "YNF": NF, "YNA": NA, "YCGIT": CGIT, "YSNAPS": list(SNAPS), "seeds": [SEED_D, SEED_F, SEED_A],
                    "arm": ARM, "K": K_RUN, "device": DEV, "torch": torch.__version__}}
FL = {"F": 0.0}


def log(*a):
    print("[%7.1fs]" % (time.time() - T0), *a, flush=True)


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def dump():
    with open(os.path.join(OUT, "results.json.tmp"), "w") as fh:
        json.dump(RES, fh, indent=1, default=str)
    os.replace(os.path.join(OUT, "results.json.tmp"), os.path.join(OUT, "results.json"))


def stop(marker, why):
    RES["stop"].append("%s: %s" % (marker, why))
    log("STOP %s: %s" % (marker, why))


class tf32:
    """contract rev 2.7 L79-L83: set torch.backends.cuda.matmul.allow_tf32 for one phase, log it, restore the previous value"""
    def __init__(self, on, phase):
        self.on, self.phase = on, phase

    def __enter__(self):
        self.prev = torch.backends.cuda.matmul.allow_tf32
        torch.backends.cuda.matmul.allow_tf32 = self.on
        log("TF32 %s | phase %s" % (torch.backends.cuda.matmul.allow_tf32, self.phase))
        RES.setdefault("tf32_phases", []).append([self.phase, torch.backends.cuda.matmul.allow_tf32])

    def __exit__(self, *a):
        torch.backends.cuda.matmul.allow_tf32 = self.prev
        log("TF32 %s | phase %s" % (self.prev, "restored" if self.prev else "readouts (resumed)"))


def load_pinned(rel, h):
    p = os.path.join(SD, rel)
    got = md5(p)
    if got != h:
        sys.exit("ABORT: %s md5 %s != pinned %s" % (p, got, h))
    return torch.load(p, map_location="cpu")


# ------------------------------------------------------------------------------------------------ vector helpers (dicts)
def add(a, b, s=1.0):
    return {k: a[k] + s * b[k] for k in a}


def scale(a, s):
    return {k: s * v for k, v in a.items()}


def dot(a, b):
    return sum(float((a[k] * b[k]).sum()) for k in a)


def norm(a):
    return math.sqrt(dot(a, a))


def mask(t, names):
    return {k: (v if k in names else torch.zeros_like(v)) for k, v in t.items()}


def to64(t):
    return {k: v.to(DEV).to(F64) for k, v in t.items()}


def finite(t):
    return all(bool(torch.isfinite(v).all()) for v in t.values())


# ------------------------------------------------------------------------------------------------ E9 range projection
# a1late.py L323-395 (the `project` of held/P2/cgchk.py; ESTIMATORS E9), copied with one switch: `scale_term`.  The full
# projector (scale_term=True) also removes the LayerNorm scale direction theta_S over S = {emb, pos, *.o, *.w2, *.c2}, which lies
# partly OUTSIDE block mu (emb, pos, c2).  The block projector (scale_term=False, every input and output masked to mu) keeps only
# the within-mu symmetry nulls (lin_proj on mu tensors, the q/k and v/o Sylvester nulls): null(G_D) cap span(mu) as tm4 W4 asks.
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


def make_project(th, scale_term=True, keep=None):
    th = to64(th)
    S = [k for k in th if k in ("emb", "pos") or k.split(".")[-1] in ("o", "w2", "c2")]
    s_den = sum(float((th[k] ** 2).sum()) for k in S)
    sol = {}
    for b in range(ys.NB):
        q, k_, v, o = (th["b%d.%s" % (b, s)] for s in "qkvo")
        sol[b] = (_sylv(q @ q.T, k_ @ k_.T), _sylv(v @ v.T, o.T @ o))

    def nl_null(a):
        z = {k: torch.zeros_like(w) for k, w in a.items()}
        if scale_term:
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

    m_ = (lambda t: mask(t, keep)) if keep is not None else (lambda t: t)

    def project(a, rounds=6):
        r = m_(lin_proj(m_(to64(a))))
        for _ in range(rounds):
            r = m_({k: r[k] - w for k, w in nl_null(r).items()})
            r = m_(lin_proj(r))
        return r
    return project


# ------------------------------------------------------------------------------------------------ range projection, solved directly
# contract rev 2.8 "Range projection".  pair_columns: verbatim from bench/e9r_rounds.py (md5 36cef7cb9dc64849226f6f9b4e9ee940); the cut
# and the pair solve are class Limit's there.  lin_proj, _sylv and make_project above are unchanged (test_mop.py, mop.py use them).
CUT = 1e-10              # [numerical rank cut, stated parameter] singular values <= CUT * sigma_max are cut (e9r_rounds.py)
TOL_PROJ = 1e-10         # contract: both residuals of x = P a, relative to |a| (E9R's TOL_REF)


class ProjectorResidual(Exception):
    pass


def pair_columns(th, b, pair):
    """[mean directions | symmetry tangent directions] of one (block, pair) in the coordinates (vec X, vec Y), row-major.
    (q,k): lin_proj removes the mean over axis 1 of q and of k; tangent (M q, -M^T k).
    (v,o): lin_proj removes the mean over axis 1 of v and over axis 0 of o; tangent (M v, -o M)."""
    X, Y = (th["b%d.%s" % (b, s)] for s in pair)
    d = X.shape[0]
    assert X.shape == (d, d) and Y.shape == (d, d), "square blocks expected"
    n = d * d
    A = torch.zeros(2 * n, 2 * d + n, dtype=F64)
    for i in range(d):                                      # mean directions
        A[i * d:(i + 1) * d, i] = 1.0                       # row i of X
        if pair == "qk":
            A[n + i * d:n + (i + 1) * d, d + i] = 1.0       # row i of Y = k
        else:
            A[n + i:2 * n:d, d + i] = 1.0                   # column i of Y = o
    col = 2 * d
    for i in range(d):                                      # tangent directions, M = e_i e_j^T
        for j in range(d):
            A[i * d:(i + 1) * d, col] = X[j, :]             # row i of M X is row j of X
            if pair == "qk":
                A[n + j * d:n + (j + 1) * d, col] = -Y[i, :]        # row j of -M^T k is -row i of k
            else:
                A[n + j:2 * n:d, col] = -Y[:, i]                    # column j of -o M is -column i of o
            col += 1
    return A


def cell(fn, name):
    """a free variable of an installed closure (the projector's own nl_null, and nl_null's S)"""
    return dict(zip(fn.__code__.co_freevars, (c.cell_contents for c in fn.__closure__)))[name]


class DirectProj:
    """P_inf at theta, block mu and full.  Local null span: the mean directions of lin_proj and the q/k, v/o symmetry tangents, block
    diagonal, so local(a) = lin_proj(a) on every tensor except q, k, v, o, which get the dense pair solve (lin_proj's part of w1, w2
    is their mean removal).  block(a): input and output masked to mu.  full(a): local(a), then theta_S by one Gram-Schmidt step
    against t = local(theta_S) (exact for span(local) + span(theta_S); theta_S is null only up to eps_LN, THEORY 2.8).
    The SVD is float64 on the CPU (E9R's arithmetic); only the kept left vectors move to the device."""
    def __init__(self, th, keep, tag):
        want = {"b%d.%s" % (b, s) for b in range(ys.NB) for s in ("q", "k", "v", "o", "w1", "w2")}
        assert set(keep) == want, "block mu differs: %s" % sorted(set(keep) ^ want)
        self.keep, self.tag = set(keep), tag
        self.P6_mu = make_project(th, scale_term=False, keep=self.keep)      # installed, 6 rounds: record only
        self.P6_full = make_project(th, scale_term=True)                     # installed, 6 rounds: record only
        self.nl_mu, self.nl_full = cell(self.P6_mu, "nl_null"), cell(self.P6_full, "nl_null")
        thc = {k: v.detach().to("cpu", F64) for k, v in th.items()}
        self.U, self.stats, self.checks = {}, {}, {}
        t0 = time.time()
        for b in range(ys.NB):
            for pair in ("qk", "vo"):
                A = pair_columns(thc, b, pair)
                U, S, _ = torch.linalg.svd(A, full_matrices=False)
                smax = float(S[0])
                kept = S > CUT * smax
                self.U[(b, pair)] = U[:, kept].to(DEV)
                st = {"columns": int(A.shape[1]), "kept": int(kept.sum()), "smallest_kept_over_max": float(S[kept].min()) / smax,
                      "largest_cut_over_max": float(S[~kept].max()) / smax if bool((~kept).any()) else None}
                self.stats["b%d.%s" % (b, pair)] = st
                log("PINF %s b%d %s: columns %d rank kept %d smallest kept/max %.3g largest cut/max %s" % (
                    tag, b, pair, st["columns"], st["kept"], st["smallest_kept_over_max"],
                    "none" if st["largest_cut_over_max"] is None else "%.3g" % st["largest_cut_over_max"]))
        thS = to64(th)
        S_names = set(cell(self.nl_full, "S"))                               # make_project's own S
        self.t = self.local(mask(thS, S_names))
        self.tt = dot(self.t, self.t)
        assert self.tt > 0, "theta_S lies in the local null span"
        log("PINF %s: SVDs %.0f s | |local theta_S|/|theta_S| %.3g" % (tag, time.time() - t0, math.sqrt(self.tt) / norm(mask(thS, S_names))))

    def local(self, a):
        x = lin_proj(a)
        for b in range(ys.NB):
            for pair in ("qk", "vo"):
                names = ["b%d.%s" % (b, s) for s in pair]
                v = torch.cat([a[n].reshape(-1) for n in names])
                U = self.U[(b, pair)]
                v = v - U @ (U.T @ v)
                m = a[names[0]].numel()
                x[names[0]] = v[:m].reshape(a[names[0]].shape).clone()
                x[names[1]] = v[m:].reshape(a[names[1]].shape).clone()
        return x

    def block(self, a):
        return mask(self.local(mask(to64(a), self.keep)), self.keep)

    def full(self, a):
        y = self.local(to64(a))
        return add(y, self.t, -dot(y, self.t) / self.tt)

    def checked(self, name, a, full=False):
        """x = P a with the contract's two residuals (N = the installed nl_null), the removed share and the record against 6 rounds"""
        a = to64(a) if full else mask(to64(a), self.keep)
        x = self.full(a) if full else self.block(a)
        na, nx = norm(a), norm(x)
        Nx = self.nl_full(x) if full else mask(self.nl_mu(x), self.keep)
        res_lin, res_nl = norm(add(x, lin_proj(x), -1.0)) / na, norm(Nx) / na
        removed = norm(add(a, x, -1.0)) / na
        p6 = norm(add((self.P6_full if full else self.P6_mu)(a, rounds=6), x, -1.0)) / nx
        ok = res_lin <= TOL_PROJ and res_nl <= TOL_PROJ                      # a NaN fails
        self.checks[name] = {"projector": "full" if full else "block", "res_lin_proj": res_lin, "res_nl_null": res_nl, "ok": ok,
                             "removed_share": removed, "record_P6a_minus_x_over_x": p6}
        log("PROJ %s %-12s %-5s | removed |a-x|/|a| %.6g | res lin_proj %.3g nl_null %.3g (limit %g) %s | record |P6 a - x|/|x| %.6g"
            % (self.tag, name, "full" if full else "block", removed, res_lin, res_nl, TOL_PROJ, "OK" if ok else "FAIL", p6))
        if not ok:
            why = "%s %s: lin_proj %.3g nl_null %.3g > %g" % (self.tag, name, res_lin, res_nl, TOL_PROJ)
            print("PROJECTOR RESIDUAL: %s INVESTIGATE" % why, flush=True)
            stop("PROJECTOR RESIDUAL", why + " INVESTIGATE; no number is read")
            RES["projector_failed"] = {"at": why, "checks": self.checks}
            raise ProjectorResidual(why)
        return x


# ------------------------------------------------------------------------------------------------ forms from forward-mode only
def forms(p, x, y, dirs, pairs, gdirs, ch=128):
    """per-sequence (float64, CPU) bilinear forms b_i(u, v) = sum_t dz_u^T H_l dz_v / T (mean_i = u^T G v on the set, the same G
    as stepgap.Gv), and per-sequence gradient forms g_i . u = sum_t (softmax - onehot) . dz_u / T (mean_i = g . u).  JVPs only."""
    out = {("b",) + pr: [] for pr in pairs}
    out.update({("g", u): [] for u in gdirs})
    need = sorted(set([a for pr in pairs for a in pr] + list(gdirs)))
    for i in range(0, x.shape[0], ch):
        xc, yc = x[i:i + ch], y[i:i + ch]
        f = lambda q: ys.fwd(q, xc)  # noqa: E731
        dz = {}
        for nm in need:
            z, dz[nm] = jvp(f, (p,), ({k_: dirs[nm][k_] for k_ in p},))
        pr_ = torch.softmax(z, -1)
        H = lambda t: pr_ * t - pr_ * (pr_ * t).sum(-1, keepdim=True)  # noqa: E731
        for a, b in pairs:
            out[("b", a, b)].append((dz[a] * H(dz[b])).sum((-1, -2)).to(F64).cpu() / ys.T)
        if gdirs:
            gz = pr_ - torch.nn.functional.one_hot(yc, ys.O).to(pr_.dtype)
            for u in gdirs:
                out[("g", u)].append((gz * dz[u]).sum((-1, -2)).to(F64).cpu() / ys.T)
        FL["F"] += 2 * len(need) * xc.shape[0] / ys.B
    return {k: torch.cat(v) for k, v in out.items()}


def seq_losses(p, x, y):
    out = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 128):
            z, yc = ys.fwd(p, x[i:i + 128]), y[i:i + 128]
            out.append(torch.nn.functional.cross_entropy(z.reshape(-1, ys.O), yc.reshape(-1), reduction="none")
                       .reshape(-1, ys.T).mean(1).to(F64))
    FL["F"] += x.shape[0] / ys.B
    return torch.cat(out).cpu()


def mse(v):
    return float(v.std() / math.sqrt(v.numel())) if v.numel() > 1 else float("nan")


def ratio_se(num, den):
    """mean(num)/mean(den) and its paired delta-method SE (contract L26: SE_R by the paired per-sequence delta method)"""
    n, a, b = num.numel(), float(num.mean()), float(den.mean())
    r = a / b
    va, vb, cab = float(num.var()), float(den.var()), float(((num - a) * (den - b)).mean() * n / (n - 1))
    return r, math.sqrt(max(va - 2 * r * cab + r * r * vb, 0.0) / n) / abs(b)


# ------------------------------------------------------------------------------------------------ the edge estimate (batch k32)
def rho32(th, u, x):
    """rootR.radius (rootR.norms + rootR.radius_from_norms, imported, not local, so RHOFIX's rootR change is inherited at install)
    on the order-32 output Taylor coefficients along u/|u| (u normalised before the root test) on the batch x, rescaled to
    units of u (p1_rough.py k32, the cap OH1 v4 uses).  """ + RHO_LABEL
    if os.environ.get("YFORCE_NAN_RHO") == "1":                     # negative test only; refused outside smoke mode (below)
        return float("nan")
    nu = norm(u)
    uu = scale(u, 1.0 / nu)
    cols = []
    with torch.no_grad():
        for i in range(0, x.shape[0], 256):
            zs, _ = series.taylor(th, uu, x[i:i + 256], 32)
            cols.append(torch.stack([z.to(F64).reshape(-1) for z in zs]))
    FL["F"] += 106.3 * x.shape[0] / ys.B                            # series_flops(32) = 106.3 F per batch (F21's row, FL1)
    r = rootR.radius(torch.cat(cols, 1))
    return r / nu


# ------------------------------------------------------------------------------------------------ Muon state, step, memory
def muon_step(k):
    """theta_k (float64), Muon's composite step d_k = theta_{k+1} - theta_k by the published code (bso.muon_build/muon_set_lr,
    as muon_replay.py), batch k+1 = pool[kB:(k+1)B], and m^Mu (contract L15): Muon group g.lerp(buf_new, 0.95) with
    buf_new = buf.lerp(g, 0.05) (muon.py L35-36); aux group exp_avg_new / (1 - 0.8^(k+1)) (muon.py L133, step = adam_step + 1)."""
    st = load_pinned(os.path.join(MUON_DIR, "state_%05d.pt" % k), MUON_STATES[k])
    assert st["k"] == k and st["arm"] == ARM and st["K"] == K_RUN and st["loss"] == "ce" and st["seed"] == 5, "state metadata"
    mu = bso.import_muon()
    p = {n: v.to(DEV).clone().requires_grad_(True) for n, v in st["params"].items()}
    opt, mk, ak = bso.muon_build(p, ARM, mu)
    for n in mk:
        opt.state[p[n]]["momentum_buffer"] = st["momentum_buffer"][n].to(DEV).clone()
    steps_ok = True
    for n in ak:
        opt.state[p[n]].update(exp_avg=st["exp_avg"][n].to(DEV).clone(), exp_avg_sq=st["exp_avg_sq"][n].to(DEV).clone(),
                               step=int(st["adam_step"][n]))
        steps_ok &= int(st["adam_step"][n]) == k
    x, y = POOL[0][k * ys.B:(k + 1) * ys.B], POOL[1][k * ys.B:(k + 1) * ys.B]
    with tf32(True, "reference: muon_step k=%d (batch k+1, d_k, m^Mu)" % k):    # rev 2.7 L80: Muon's step on MF3's trajectory
        bso.muon_set_lr(opt, ARM, k + 1, K_RUN)
        opt.zero_grad()
        L = ys.loss_fn(ys.fwd(p, x), y)
        L.backward()
        g = {n: p[n].grad.detach().clone() for n in p}
        m = {}
        for n in mk:
            buf = opt.state[p[n]]["momentum_buffer"].clone().lerp_(g[n], 1 - bso.MUON_MOMENTUM)
            m[n] = g[n].clone().lerp_(buf, bso.MUON_MOMENTUM)
        b1 = bso.AUX_BETAS[0]
        for n in ak:
            e1 = opt.state[p[n]]["exp_avg"].clone().lerp_(g[n], 1 - b1)
            m[n] = e1 / (1 - b1 ** (int(st["adam_step"][n]) + 1))
        th = {n: p[n].detach().clone() for n in p}
        opt.step()
    FL["F"] += 3 + sum(bso.ns_flops(p[n].shape) for n in mk) / bso.F_FWD
    d = {n: p[n].detach().to(F64) - th[n].to(F64) for n in p}
    info = {"batch_loss": float(L.detach()), "adam_step_equals_k": steps_ok, "t_bias_exponent": k + 1,
            "lr_call": [gq["lr"] for gq in opt.param_groups], "norm_d": norm(d), "norm_m": norm(to64(m)),
            "muon_group": mk, "aux_group": ak}
    m = {n: m[n] for n in th}                                         # key order of theta (torch.func needs one tree structure)
    return to64(th), d, to64(m), (x, y), info, (mk, ak)


def replay(k0, k1, target_k):
    """replay k0 -> k1 and compare with the saved state target_k (contract L65)"""
    st = load_pinned(os.path.join(MUON_DIR, "state_%05d.pt" % k0), MUON_STATES[k0])
    mu = bso.import_muon()
    p = {n: v.to(DEV).clone().requires_grad_(True) for n, v in st["params"].items()}
    opt, mk, ak = bso.muon_build(p, ARM, mu)
    for n in mk:
        opt.state[p[n]]["momentum_buffer"] = st["momentum_buffer"][n].to(DEV).clone()
    for n in ak:
        opt.state[p[n]].update(exp_avg=st["exp_avg"][n].to(DEV).clone(), exp_avg_sq=st["exp_avg_sq"][n].to(DEV).clone(),
                               step=int(st["adam_step"][n]))
    for k in range(k0 + 1, k1 + 1):
        x, y = POOL[0][(k - 1) * ys.B:k * ys.B], POOL[1][(k - 1) * ys.B:k * ys.B]
        bso.muon_set_lr(opt, ARM, k, K_RUN)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
    sv = load_pinned(os.path.join(MUON_DIR, "state_%05d.pt" % target_k), MUON_STATES[target_k])["params"]
    dmax = max(float((p[n].detach().cpu() - sv[n]).abs().max()) for n in p)
    rel = math.sqrt(sum(float((p[n].detach().cpu().double() - sv[n].double()).pow(2).sum()) for n in p)
                    / sum(float(sv[n].double().pow(2).sum()) for n in p))
    return dmax, rel


# ------------------------------------------------------------------------------------------------ E12 rules (inline)
# theory/ESTIMATORS.md E12 (merged 80d187e; tm5 C1-C4), cited by contract rev 2.6 L26-L29, L41-L48.
# INLINE COPY: replace by `import measerr` (bench/measerr.py, the shared module staged as held/D3/code_r33/bench_measerr.py)
# once it is installed; until then these functions are the E12 instance for D1 and are audited with this file.
E12 = "theory/ESTIMATORS.md E12 (merged 80d187e; C1-C4)"
R_MAX = math.sqrt(0.1)        # E12 (c)1(i): r_max = sqrt(p), p = 0.1 = D1's eta precision (contract L28): 0.316, not 0.3 (tm5 W3)
DN_FLOOR = 1e-4               # E12 (d) floor, KG1 (contract L26)
TWO_SE = "2 SE per state, E12 (e) convention; no family-wise error claim"


def e12_se(v):
    """E12 (a)4: SE of the mean over iid units (sequences of F, or quarters of D)"""
    return float(v.std(unbiased=True) / math.sqrt(v.numel()))


def e12_resolve(Dn):
    """E12 (d): resolvability first; a resolved negative Dn is its own reported outcome"""
    m, s = float(Dn.mean()), e12_se(Dn)
    if m > 0 and m >= 2 * s and m >= DN_FLOOR:
        st = "resolvable"
    elif m < 0 and -m >= 2 * s:
        st = "resolved negative"
    else:
        st = "unresolved"
    return {"status": st, "mean": m, "se": s}


def e12_point(Z):
    """E12 (a)1: one paired contrast Z_i = N_i - 0.5 Dn_i over F's sequences; above / below / indeterminate"""
    m, s = float(Z.mean()), e12_se(Z)
    side = ">0.5" if m >= 2 * s else ("<0.5" if m <= -2 * s else "indeterminate (|mean Z| < 2 SE)")
    return {"side": side, "Z": [m, s]}


def e12_band(Zf, eta, se_eta, cap, shapef):
    """E12 (c): band a, b, c = eta -/+ 2 SE_eta clipped to [0, cap]; above by (c)2 on Z(a), Z(b), Z(c); below by (c)3's five-point
    rule (Z(a), Z(b), Z(c), T_R, T_L, clipped-spacing weights), each its own per-sequence contrast with its own SE (C2);
    indeterminate as h_R -> 0 (C3), when b sits at the cap (c)4, or when r_eta > r_max (c)1(i).  Zf(s) -> per-sequence Z at step s."""
    out = {"eta": eta, "se_eta": se_eta, "r_eta": (se_eta / abs(eta)) if eta else float("inf"), "r_max": R_MAX, "e12": E12}
    if not (math.isfinite(eta) and eta > 0):
        out["side"] = "indeterminate (eta <= 0 or non-finite)"
        return out
    if out["r_eta"] > R_MAX:
        out["side"] = "indeterminate (r_eta %.3g > r_max %.3f, E12 (c)1(i))" % (out["r_eta"], R_MAX)
        return out
    a, b, c = eta - 2 * se_eta, eta, eta + 2 * se_eta
    lo_clip, hi_clip = a < 0, math.isfinite(cap) and c > cap
    a, c = max(a, 0.0), (min(c, cap) if math.isfinite(cap) else c)
    out.update({"band": [a, b, c], "clipped_low": lo_clip, "clipped_at_cap": hi_clip})
    if math.isfinite(cap) and b >= cap:
        out["side"] = "indeterminate (band centre at the cap: cap kink, E12 (c)4)"
        return out
    hL, hR = b - a, c - b
    if hL <= 1e-12 * b or hR <= 1e-12 * b:
        out["side"] = "indeterminate (band spacing -> 0 at a clip, E12 C3)"
        return out
    Za, Zb, Zc = Zf(a), Zf(b), Zf(c)
    TR = Zb + (Zb - Za) * (hR / hL)
    TL = Zb + (Zb - Zc) * (hL / hR)
    st = {n: [float(v.mean()), e12_se(v)] for n, v in (("Z(a)", Za), ("Z(b)", Zb), ("Z(c)", Zc), ("T_R", TR), ("T_L", TL))}
    out["five"] = st
    out["weights"] = {"h_L": hL, "h_R": hR, "T_R": "Z(b)+(Z(b)-Z(a)) h_R/h_L", "T_L": "Z(b)+(Z(b)-Z(c)) h_L/h_R"}
    above = all(st[n][0] >= 2 * st[n][1] for n in ("Z(a)", "Z(b)", "Z(c)"))
    below = all(m <= -2 * s for m, s in st.values())
    out["side"] = ">0.5" if above else ("<0.5" if below else "indeterminate (band not cleared at 2 SE)")
    if hi_clip or lo_clip:
        out["t2"] = "n/a (clipped)"
    else:                                                            # E12 (c)5: printed, not a decision term
        N2 = 2.0 * ((Zc - Zb) / hR - (Zb - Za) / hL) / (hL + hR)     # N'' = Z'' (Dn does not depend on eta)
        t2 = 0.5 * N2 * se_eta ** 2
        out["t2"] = [float(t2.mean()), e12_se(t2), "1/2 N'' SE_eta^2 signed (sign of N''), |t2| = %.3e [truncation: second order], record"
                     % abs(float(t2.mean()))]
    if out["side"] == "<0.5":                                        # tm5 W4: shape over the band on A, per counted 'below'
        out["shape_on_A"] = shapef(a, b, c)
    return out


# ------------------------------------------------------------------------------------------------ readout (1)
def readout1(k):
    th, d, m, (xb, yb), info, (mk, ak) = muon_step(k)
    LF = seq_losses(th, XF, YF)
    rec = {"k": k, "step": info, "labels": [LABEL, MEM_LABEL["Mu"], G_LABEL, RHO_LABEL, TWO_SE]}
    dirs = {"u": d}
    fD = forms(th, XD, YD, dirs, [("u", "u")], ["u"])
    fB = forms(th, xb, yb, dirs, [("u", "u")], [])
    uGDu, uGBu = float(fD[("b", "u", "u")].mean()), float(fB[("b", "u", "u")].mean())
    mu_dot, gD_dot = dot(m, d), float(fD[("g", "u")].mean())
    rec["H3"] = {"uG_Bu": uGBu, "uG_Du": uGDu, "holds": uGBu > 0 and uGDu > 0}
    if not rec["H3"]["holds"]:
        stop("INVESTIGATE", "k=%d (H3) u^T G u <= 0 (G_B %.3g, G_D %.3g)" % (k, uGBu, uGDu))
    eta = {"eta_B": -mu_dot / uGBu, "eta_m": -mu_dot / uGDu, "eta_D": -gD_dot / uGDu}
    a_, b_ = fD[("g", "u")], fD[("b", "u", "u")]
    n_ = b_.numel()
    se_eta = {"eta_B": 0.0,                                            # a function of batch k+1 only: no set-D sampling term
              "eta_m": abs(eta["eta_m"]) * mse(b_) / abs(uGDu),
              "eta_D": abs(eta["eta_D"]) * math.sqrt(max(float(a_.var()) / gD_dot ** 2 + float(b_.var()) / uGDu ** 2
                                                         - 2 * float(((a_ - a_.mean()) * (b_ - b_.mean())).sum() / (n_ - 1))
                                                         / (gD_dot * uGDu), 0.0) / n_)}
    rec["se_eta_label"] = "eta's set-D SE by the first-order delta method, used only where r_eta <= r_max (E12 (c)1(i))"
    rho = rho32(th, d, xb)
    rec.update({"rho_hat_32_units_of_d": rho, "eta_raw": dict(eta), "se_eta": se_eta})
    if not (math.isfinite(rho) and rho > 0):                         # contract code item: NaN / <= 0 / inf rho_hat -> INVESTIGATE
        stop("INVESTIGATE", "k=%d rho_hat_32 = %s (non-finite or <= 0): unclassified, never 'inside R'" % (k, rho))
        rec.update({"investigate": True, "resolvable": False, "status": "investigate", "R": {}, "N_etaB": None})
        return rec
    cap = 0.999 * rho
    rec["cap_0.999"] = cap
    s_A, LA, flag = sg.line(th, d, XA, YA, cap)
    FL["F"] += 25 * NA / ys.B
    rec["s_A"] = {"value": s_A, "L_A": LA, "grid_end": flag or None, "cap_set": flag == "hi",
                  "label": ("cap-set (at 0.999 rho_hat_32): left R or unclassified" if flag == "hi" else "membership in R by estimate only")
                  + "; [stand-in: 25-point log grid on A, spacing x1.47; Dn understated by <= ~4% for a quadratic line] (cam S2)"}
    capped = {}
    for nm, v in eta.items():
        vc = min(v, cap)
        capped[nm] = {"value": vc, "cap_set": bool(v >= cap), "nonpositive": v <= 0,
                      "label": "cap-set (at 0.999 rho_hat_32): left R or unclassified" if v >= cap else ""}
    rec["eta"] = capped

    cache = {}

    def dec(s):                                                      # per-sequence one-step decrease on F at step s along d
        s = float(s)
        if s in cache:
            return cache[s]
        v = LF - seq_losses(add(th, scale(d, s)), XF, YF)
        FL["F"] += NF / ys.B
        cache[s] = v
        if not bool(torch.isfinite(v).all()):
            stop("left R or unclassified", "k=%d %s at s=%.4g" % (k, NONFIN, s))
            if s <= rho / 2:
                stop("INVESTIGATE", "k=%d non-finite loss at s = %.4g <= rho_hat_32/2" % (k, s))
        return v

    d1, dA = dec(1.0), dec(s_A)
    Dn = dA - d1
    rec["Dn"] = e12_resolve(Dn)
    rec["status"] = rec["Dn"]["status"]
    rec["resolvable"] = rec["status"] == "resolvable"
    Zf = lambda s: (dec(s) - d1) - 0.5 * Dn                          # noqa: E731  E12 (a)1: Z_i = N_i - 0.5 Dn_i

    def shapef(a, b, c):                                             # tm5 W4: 3-point shape of L_A over the band (record only)
        L = [float(seq_losses(add(th, scale(d, s)), XA, YA).mean()) for s in (a, b, c)]
        FL["F"] += 3 * NA / ys.B
        s2 = (L[2] - L[1]) / (c - b) - (L[1] - L[0]) / (b - a)
        mono = (L[0] - L[1]) * (L[1] - L[2]) > 0
        return {"L_A": L, "shape": "convex" if s2 > 0 else "concave", "monotone": mono,
                "label": "3-point L_A on set A over the band (E12 Scope: the shape hypothesis is the contract's), record only"}

    rec["R"] = {}
    NB = dec(capped["eta_B"]["value"]) - d1                           # N(eta*_B) per sequence (branch (a) guard)
    rec["N_etaB"] = {"mean": float(NB.mean()), "se": e12_se(NB), "not_resolved_negative": float(NB.mean()) > -2 * e12_se(NB),
                     "label": "N(eta*_B) = dF(eta*_B) - dF(1); guard: mean > -2 SE (E12 (a),(d)); tolerates harm < ~2 SE/state"}
    for nm in eta:
        c = capped[nm]
        both_cap = c["cap_set"] and rec["s_A"]["cap_set"]
        Nv = dec(c["value"]) - d1
        r_read, se_read = ratio_se(Nv, Dn)
        if not rec["resolvable"]:
            res = {"side": "none (state %s)" % rec["status"]}
        elif both_cap:
            res = {"side": ">0.5 (cap-set at 0.999 rho_hat_32, R = 1 by construction; counts for (a) only; left R or unclassified)"}
        elif nm == "eta_B":                                          # the design's own value: single-point test (contract L27)
            res = e12_point(Nv - 0.5 * Dn)
        else:
            res = e12_band(Zf, eta[nm], se_eta[nm], cap, shapef)
        res.update({"both_cap_set": both_cap, "R_readout": [r_read, se_read],
                    "R_readout_label": "R = N/Dn and its delta-method SE: a readout only [truncation: first order], E12 (a)4"})
        rec["R"][nm] = res
    nonfin = [p_ for p_, v in (("eta", eta), ("se_eta", se_eta)) if not all(math.isfinite(x) for x in v.values())]
    if nonfin:
        stop("INVESTIGATE", "k=%d non-finite diagnostic: %s" % (k, nonfin))
    torch.save({"d": {n: v.cpu() for n, v in d.items()}, "m": {n: v.cpu() for n, v in m.items()}},
               os.path.join(OUT, "tensors", "d_m_%d.pt" % k))
    log("R1 k=%d |d| %.4g batch loss %.4f rho_hat_32 %.4g (d units) | eta_B %.4g eta_m %.4g eta_D %.4g (se %.2g %.2g; r_max %.3f) | "
        "s_A %.4g%s | Dn %.3e +- %.2e [%s] | N(eta_B) %.3e +- %.2e not-resolved-negative %s"
        % (k, info["norm_d"], info["batch_loss"], rho, eta["eta_B"], eta["eta_m"], eta["eta_D"], se_eta["eta_m"], se_eta["eta_D"],
           R_MAX, s_A, " (cap-set)" if rec["s_A"]["cap_set"] else "", rec["Dn"]["mean"], rec["Dn"]["se"], rec["status"],
           rec["N_etaB"]["mean"], rec["N_etaB"]["se"], rec["N_etaB"]["not_resolved_negative"]))
    for nm in eta:
        r_ = rec["R"][nm]
        log("R1 k=%d %-6s side %s | R readout %.3g +- %.2g%s%s%s" % (
            k, nm, r_["side"], r_["R_readout"][0], r_["R_readout"][1],
            (" | Z %.3e +- %.2e" % tuple(r_["Z"])) if "Z" in r_ else "",
            (" | r_eta %.3g band %s five %s t2 %s" % (r_.get("r_eta", float("nan")), ["%.4g" % v for v in r_["band"]],
                                                     {n: "%.2e+-%.1e" % tuple(v) for n, v in r_["five"].items()},
                                                     r_["t2"] if isinstance(r_["t2"], str) else "%.2e+-%.1e" % tuple(r_["t2"][:2])))
            if "five" in r_ else "", (" | shape on A %s" % r_["shape_on_A"]) if "shape_on_A" in r_ else ""))
    return rec


def rule1(recs):
    """contract rev 2.6 rule (1), in order; '>= 2' counts resolvable late states that count on the stated side (E12)"""
    late = [r for r in recs if r["k"] in LATE]
    res_late = [r for r in late if r["resolvable"]]
    cnt = lambda nm, s, pool: sum(1 for r in pool if r["R"][nm]["side"].startswith(s))  # noqa: E731
    nob = lambda pool, arms: [r for r in pool if not any(r["R"][n].get("both_cap_set") for n in arms)]  # noqa: E731
    # contract L30: a state is excluded from a branch only if an R in THAT branch's condition is cap-set (cam fix 1)
    out = {"late_resolvable": len(res_late), "n_states": len(recs),
           "resolved_negative_states": [r["k"] for r in recs if r.get("status") == "resolved negative"],
           "N_etaB_not_resolved_negative_states": sum(1 for r in recs if r.get("N_etaB") and r["N_etaB"]["not_resolved_negative"]),
           "cap_set_excluded_late": {b: [r["k"] for r in res_late if r not in nob(res_late, a)]
                                     for b, a in (("b-mem", ("eta_D", "eta_m")), ("b-op", ("eta_m", "eta_B")), ("c", ("eta_D",)))},
           "convention": TWO_SE, "e12": E12}
    if len(res_late) < 2:
        out["branch"] = "(u) undecided [step 1]: fewer than 2 late states resolvable"
    elif cnt("eta_B", ">0.5", res_late) >= 2 and out["N_etaB_not_resolved_negative_states"] >= 5 and len(recs) == 6:
        out["branch"] = ("(a) training-stage contract: R(eta*_B) counts above 0.5 at >= 2 late states and N(eta*_B) is not resolved "
                         "negative at >= 5 of 6; that contract states how it avoids F17's result (one-step optimum, higher end loss)")
    elif sum(1 for r in nob(res_late, ("eta_D", "eta_m")) if r["R"]["eta_D"]["side"] == ">0.5" and r["R"]["eta_m"]["side"] == "<0.5") >= 2:
        out["branch"] = "(b-mem) route to memory (D4, D6)"
    elif sum(1 for r in nob(res_late, ("eta_m", "eta_B")) if r["R"]["eta_m"]["side"] == ">0.5" and r["R"]["eta_B"]["side"] == "<0.5") >= 2:
        out["branch"] = "(b-op) route to an operator item (the G_B share: G_B against G_D in the scale)"
    elif sum(1 for r in nob(res_late, ("eta_D",)) if r["R"]["eta_D"]["side"] == "<0.5") >= 2:
        out["branch"] = "(c) keep Muon's scale. 1 seed, preliminary; not a closure of the O4-scale line"
    else:
        out["branch"] = "(u) undecided [step 6]: no rule met (indeterminate states included)"
    return out


# ------------------------------------------------------------------------------------------------ readout (2)
GV0 = sg.Gv


class restricted:
    """stepgap.cg calls the module-level stepgap.Gv (stepgap.py:105); bound to P_mu G_D P_mu for the solve, then restored
    (tb_split.py `restricted`, Tb's mask)"""
    def __init__(self, names):
        self.names = names

    def __enter__(self):
        names = self.names
        sg.Gv = lambda p, x, v: mask(GV0(p, x, mask(v, names)), names)
        return sg.Gv

    def __exit__(self, *a):
        sg.Gv = GV0


def solve(th, rhs, names, tag, xs=None, ys_=None):
    """CG on G x = -rhs on the data (xs, ys_) (default set D), restricted to names (P_mu G P_mu) or full G when names is None;
    snapshots SNAPS; Phi_1 at each snapshot from forward-mode forms; the true relative residual at the last;
    f_hat = [Phi1(d_250)-Phi1(d_last)]/(-Phi1(d_last)) (contract L45: a spread, not a bound)"""
    xs = XD if xs is None else xs
    ys_ = YD if ys_ is None else ys_
    t = time.time()
    if names is None:
        snaps = sg.cg(th, xs, rhs, iters=CGIT, snaps=SNAPS)
    else:
        with restricted(names):
            snaps = sg.cg(th, xs, rhs, iters=CGIT, snaps=SNAPS)
    FL["F"] += 3 * CGIT * xs.shape[0] / ys.B
    last = max(snaps)
    rec = {"label": CG_LABEL, "iterations": last, "seconds": None, "snap": {}, "n_sequences": int(xs.shape[0])}
    for it_, (x_, rr) in sorted(snaps.items()):
        xm = mask(x_, names) if names is not None else x_
        fq = forms(th, xs, ys_, {"x": xm}, [("x", "x")], [])
        xGx = float(fq[("b", "x", "x")].mean())
        rec["snap"][str(it_)] = {"residual_cg": rr, "Phi1": dot(rhs, xm) + 0.5 * xGx, "norm": norm(xm)}
    Gx = GV0(th, xs, mask(snaps[last][0], names) if names is not None else snaps[last][0])
    Gx = mask(Gx, names) if names is not None else Gx
    rec["residual_true_last"] = norm(add(Gx, rhs)) / norm(rhs)
    ks = sorted(snaps)
    mid = [s_ for s_ in ks if s_ < last]
    p_last = rec["snap"][str(last)]["Phi1"]
    p_mid = rec["snap"][str(mid[-1])]["Phi1"] if mid else float("nan")
    rec["f_hat"] = (p_mid - p_last) / (-p_last) if p_last < 0 else float("nan")
    rec["f_hat_from_to"] = [mid[-1] if mid else None, last]
    rec["gate_ok"] = bool(rec["residual_true_last"] <= 0.1 and rec["f_hat"] <= 0.1)        # contract L45
    if last < CGIT:
        rec["early_stop"] = "CG stopped at %d < %d (q^T G q <= 0)" % (last, CGIT)
    rec["seconds"] = time.time() - t
    log("CG %-26s %s | true residual %.3g | f_hat %.3g | gate %s [%.0fs]" % (
        tag, " ".join("it%s res %.3g Phi1 %.5e" % (i_, s_["residual_cg"], s_["Phi1"]) for i_, s_ in rec["snap"].items()),
        rec["residual_true_last"], rec["f_hat"], rec["gate_ok"], rec["seconds"]))
    return snaps[last][0] if names is None else mask(snaps[last][0], names), rec


def cos2_on(th, u, dref, xs, ys_):
    """c2 = (u^T G d)^2 / (u^T G u . d^T G d) with G on the data (xs, ys_)"""
    fq = forms(th, xs, ys_, {"u": u, "d": dref}, [("u", "u"), ("d", "d"), ("u", "d")], [])
    uGu = float(fq[("b", "u", "u")].mean())
    return float(fq[("b", "u", "d")].mean()) ** 2 / (uGu * float(fq[("b", "d", "d")].mean())), uGu


def op_cost(th, names, X):
    """the operator's flop cost on block mu per step, FL1's method (matrix products only, F = bso.F_FWD; knowledge/soap FACTS FL1):
    Muon: bso.ns_flops per matrix (5 Newton-Schulz iterations x 3 products, bso.py L475; FL1 item 3).  SOAP: 4 basis rotations per
    matrix per step (bso.rot_flops, as run_soap's count, bso.py L404) plus the eigenbasis refresh 4(m^3 + n^3) every 10 steps,
    amortised /10 (run_soap L405-406) [model: run_soap's counting convention, not a timing]."""
    shapes = [tuple(th[n].shape) for n in th if n in names]
    if X == "Mu":
        per = {"newton_schulz": sum(bso.ns_flops(s_) for s_ in shapes)}
        lab = "Muon's polar operator on block mu: 5 NS iterations x 3 products per matrix (bso.ns_flops; FL1)"
    else:
        per = {"rotations": sum(4 * bso.rot_flops(s_) for s_ in shapes),
               "refresh_amortised": sum(4 * (s_[0] ** 3 + s_[1] ** 3) for s_ in shapes) / 10.0}
        lab = ("SOAP's Kronecker preconditioner on block mu: 4 rotations per matrix per step + eigenbasis refresh amortised over 10 "
               "steps [model: run_soap's counting convention, FL1]")
    tot = sum(per.values())
    return {"flops": tot, "F": tot / bso.F_FWD, "parts": per, "label": lab, "n_matrices": len(shapes)}


def readout2_state(k, X):
    """one (optimizer, k): memory; PER QUARTER q of D: G_mu,q, the memory-matched block solve d_m,q^X = -G_mu,q^+ P_mu m^X and
    c2_op,q (contract rev 2.6 L35-L37); full-D record solves d_m^{full} and d_ref (record only, gate nothing)"""
    if X == "Mu":
        th, u, m, _, info, (mk, _) = muon_step(k)
    else:
        f_ = SOAP_FILES[k]
        th = to64(load_pinned(*f_["theta"]))
        u = to64(load_pinned(*f_["d"]))
        m = to64(load_pinned(*f_["m"]))
        u, m = {n: u[n] for n in th}, {n: m[n] for n in th}
        mk, _ = bso.muon_split(th)
        info = {"norm_d": norm(u), "norm_m": norm(m)}
    names = set(mk)
    gD = to64(sg.big_grad({k_: v for k_, v in th.items()}, XD, YD))
    FL["F"] += 3 * N / ys.B
    P = DirectProj(th, names, "%s k=%d" % (X, k))                 # contract rev 2.8 "Range projection": no rounds argument here
    m_mu = mask(m, names)
    rhs_mu = P.checked("P_mu m", m_mu)
    full_on_mu = mask(P.checked("P_full m_mu", m_mu, full=True), names)
    rhs_full, rhs_ref = P.checked("P_full m", m, full=True), P.checked("P_full g_D", gD, full=True)
    rec = {"optimizer": X, "k": k, "info": info, "labels": [LABEL, MEM_LABEL[X], G_LABEL, BLOCK_LABEL, ORDER1_LABEL, CG_LABEL],
           "H1": {"block_mu: |P_mu m - proj|/|P_mu m| (within-mu symmetry nulls; E9 restricted to the block)":
                      norm(add(m_mu, rhs_mu, -1)) / norm(m_mu),
                  "record: full E9 incl. theta_S scale term on P_mu m, fraction removed (tm4 W4)":
                      norm(add(m_mu, full_on_mu, -1)) / norm(m_mu),
                  "full: |m - proj|/|m|": norm(add(m, rhs_full, -1)) / norm(m),
                  "g_D: |g_D - proj|/|g_D| (H1 exact on CE; projection a numerical safeguard)": norm(add(gD, rhs_ref, -1)) / norm(gD),
                  "norm_projected_block_memory": norm(rhs_mu),
                  "note": "the projector removes the symmetry nulls only; a quarter's own data nulls are not removed, the CG gate "
                          "(true residual <= 0.1) catches a failure of (H1) on a quarter"},
           "H2": {"block_rhs_norm": norm(rhs_mu), "full_rhs_norm": norm(rhs_full), "gD_norm": norm(rhs_ref)},
           "projector": {"method": "direct solve (contract rev 2.8 'Range projection')", "cut": CUT, "tol": TOL_PROJ,
                         "pairs": P.stats, "checks": P.checks}}
    u_mu = mask(u, names)
    q = N // 4
    qs, cg_q, uGu_q = [], [], []
    for i in range(4):                                               # D's 4 disjoint quarters, each its own G_mu,q and solve
        xq, yq = XD[i * q:(i + 1) * q], YD[i * q:(i + 1) * q]
        d_q, r_q = solve(th, rhs_mu, names, "%s k=%d d_m block q%d" % (X, k, i), xq, yq)
        c2q, uGuq = cos2_on(th, u_mu, d_q, xq, yq)
        qs.append(c2q)
        cg_q.append(r_q)
        uGu_q.append(uGuq)
    qt = torch.tensor(qs, dtype=F64)
    rec["c2_op"] = {"c2": float(qt.mean()), "quarters": qs, "se": e12_se(qt),
                    "label": "quarter mean [stand-in: 256-sequence quarter G] (tm5 W2); SE = sd/sqrt 4, 3 dof (E12 (a)3, (e), C4)"}
    rec["cg_block_quarters"] = cg_q
    rec["op_cost_block_mu"] = op_cost(th, names, X)
    rec["trajectory_label"] = DIFF_TRAJ
    rec["H3"] = {"uG_mu,q_u": uGu_q, "holds": all(v > 0 for v in uGu_q)}
    d_mf, rec["cg_full_mem"] = solve(th, rhs_full, None, "%s k=%d d_m full (record)" % (X, k))
    d_ref, rec["cg_ref"] = solve(th, rhs_ref, None, "%s k=%d d_ref (record)" % (X, k))
    rec["record_cos2_full_mem"] = cos2_on(th, u, d_mf, XD, YD)[0]
    rec["record_cos2_ref"] = cos2_on(th, u, d_ref, XD, YD)[0]
    if not rec["H3"]["holds"]:
        stop("INVESTIGATE", "%s k=%d (H3) u^T G_mu,q u <= 0 on a quarter" % (X, k))
    vals = [rec["record_cos2_full_mem"], rec["record_cos2_ref"]] + qs
    if not all(math.isfinite(v) for v in vals):
        stop("INVESTIGATE", "%s k=%d non-finite diagnostic in readout (2)" % (X, k))
    log("R2 %s k=%d c2_op quarter mean %.4g +- %.3g (quarters %s) | record cos2(u, d_m full) %.4g cos2(u, d_ref) %.4g | "
        "H1 block %.3g full-E9-on-mu %.3g"
        % (X, k, rec["c2_op"]["c2"], rec["c2_op"]["se"], ["%.3g" % v for v in qs], rec["record_cos2_full_mem"],
           rec["record_cos2_ref"], list(rec["H1"].values())[0], list(rec["H1"].values())[1]))
    return rec


def print_c2_cost(k, rm, rs):
    """printout only (DERIV: D1 holds two M-op reference points); no rule or branch reads it"""
    for r in (rm, rs):
        c = r["op_cost_block_mu"]
        log("C2OP k=%s %-4s c2_op %.4g +- %.3g | operator cost on block mu %.4g flops = %.4g F per step (%s) [%s]"
            % (k, r["optimizer"], r["c2_op"]["c2"], r["c2_op"]["se"], c["flops"], c["F"], c["label"], DIFF_TRAJ))


def rule2_k(k, rm, rs):
    """per k: E12 (a)3 contrasts paired per quarter, V2_q = c2_Mu,q - 2 c2_SOAP,q and Vh_q = 2 c2_Mu,q - c2_SOAP,q; SE = sd/sqrt 4
    (3 dof); c2_SOAP resolvable first (mean >= 2 SE); Q_op and its delta SE a readout only; the additive CG-inexactness band"""
    cm = torch.tensor(rm["c2_op"]["quarters"], dtype=F64)
    cs = torch.tensor(rs["c2_op"]["quarters"], dtype=F64)
    V2, Vh = cm - 2 * cs, 2 * cm - cs
    gates = [r_["gate_ok"] for r in (rm, rs) for r_ in r["cg_block_quarters"]]
    fh = [r_["f_hat"] for r in (rm, rs) for r_ in r["cg_block_quarters"]]
    fmax = max(fh) if all(math.isfinite(v) for v in fh) else float("nan")
    w = fmax / (1 - fmax) if math.isfinite(fmax) and fmax < 1 else float("nan")
    mM, mS = float(cm.mean()), float(cs.mean())
    Q = mM / mS
    seQ = abs(Q) * math.sqrt((e12_se(cm) / mM) ** 2 + (e12_se(cs) / mS) ** 2)
    out = {"V2": [float(V2.mean()), e12_se(V2)], "Vh": [float(Vh.mean()), e12_se(Vh)],
           "c2_SOAP": [mS, e12_se(cs)], "c2_SOAP_resolved": mS >= 2 * e12_se(cs),
           "counts": all(gates), "gates_8_quarter_solves": gates, "f_hat_max": fmax,
           "record_solve_gates": [r[g]["gate_ok"] for r in (rm, rs) for g in ("cg_full_mem", "cg_ref")],
           "cg_band_additive": {"V2": w * (mM + 2 * mS), "Vh": w * (2 * mM + mS),
                                "label": "|V_hat - V| <= (f/(1-f)) (...), f <= f_hat max: spread-based, not an error bound"},
           "Q_op_readout": [Q, seQ, "readout only: Q_op = quarter-mean ratio, delta-method SE [truncation: first order]; ignores the quarter "
                                    "covariance (E12 (a)3) (cam W2)"],
           "convention": "2 SE at 3 dof: t/z = 1.43 at 90% one-sided, P(|t3| > 2) = 0.139 under a normal-units reading (E12 C4); "
                         "no probability claimed", "label": DIFF_TRAJ}
    log("RULE2 k=%s V2 %.4g +- %.3g | Vh %.4g +- %.3g | c2_SOAP %.4g +- %.3g resolved %s | counts %s (8 quarter gates %s, f_hat max %.3g, "
        "band V2 %.3g Vh %.3g) | Q_op readout %.4g +- %.3g [%s]"
        % (k, out["V2"][0], out["V2"][1], out["Vh"][0], out["Vh"][1], mS, e12_se(cs), out["c2_SOAP_resolved"], out["counts"],
           sum(gates), fmax, out["cg_band_additive"]["V2"], out["cg_band_additive"]["Vh"], Q, seQ, DIFF_TRAJ))
    print_c2_cost(k, rm, rs)
    return out


def rule2(per_k):
    out = {"per_k": {str(k): rule2_k(k, rm, rs) for k, (rm, rs) in per_k.items()}, "label": DIFF_TRAJ, "e12": E12}
    pk = list(out["per_k"].values())
    ge = lambda v: v[0] >= 2 * v[1]                                    # noqa: E731
    le = lambda v: v[0] <= -2 * v[1]                                   # noqa: E731
    if not all(v["counts"] for v in pk) or not all(v["c2_SOAP_resolved"] for v in pk):
        out["branch"] = "(u2) undecided [step 1]: a k does not count (CG gate) or c2_SOAP unresolved at a k"
    elif all(ge(v["V2"]) for v in pk):
        out["branch"] = "(op-Mu) V2 >= 2 SE at both k: D2's statement is drafted next (theory/inbox)"
    elif all(le(v["Vh"]) for v in pk):
        out["branch"] = "(op-SOAP) Vh <= -2 SE at both k: D2 is not drafted for operator reasons"
    elif all(le(v["V2"]) and ge(v["Vh"]) for v in pk):
        out["branch"] = ("(same) the operators do not separate at factor 2 on block mu; the operator part of R9 is not located "
                         "there, at the step level only")
    else:
        out["branch"] = "(u2) undecided [step 5]: otherwise"
    out["readings_label"] = "own states, 1 seed, preliminary, not a closure of D2/R9"
    return out


# ------------------------------------------------------------------------------------------------ main
def provenance():
    root = os.path.realpath(os.path.join(os.path.dirname(bso.__file__), "..", ".."))
    try:
        head = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", root, "status", "--porcelain", "bs_optimizer/bench"], capture_output=True,
                               text=True).stdout.strip()
    except Exception as e:  # noqa: BLE001
        head, dirty = "unknown (%s)" % e, "unknown"
    mods = {n: md5(m.__file__) for n, m in (("d1_scale", sys.modules[__name__]), ("yardstick_seq", ys), ("stepgap", sg),
                                              ("series", series), ("rootR", rootR), ("bso", bso))}
    return {"commit": head, "bench_tree_clean": dirty == "", "bench_status": dirty, "md5": mods}


def rule1_selftest():
    """smoke only (cam S3 / fix 1): rule (1) on constructed records; per-branch cap-set exclusion (contract L30)"""
    def rec(k, sides, capB=False):
        R = {n: {"side": sd, "both_cap_set": (capB and n == "eta_B")} for n, sd in sides.items()}
        return {"k": k, "resolvable": True, "status": "resolvable", "R": R,
                "N_etaB": {"not_resolved_negative": False}}
    base = {"eta_B": "indeterminate", "eta_m": "indeterminate", "eta_D": "<0.5"}
    cases = {
        "c_with_etaB_capset": ([rec(k, dict(base, eta_B=">0.5 (cap-set)"), capB=(k != 580)) for k in (100, 150, 300, 500, 540, 580)], "(c)"),
        "c_no_capset": ([rec(k, base) for k in (100, 150, 300, 500, 540, 580)], "(c)"),
        "bmem_positive": ([rec(k, {"eta_B": "indeterminate", "eta_m": "<0.5", "eta_D": ">0.5"}) for k in (500, 540)]
                                    + [rec(k, {"eta_B": "indeterminate", "eta_m": "<0.5", "eta_D": ">0.5"}) for k in (580,)], "(b-mem)"),
    }
    ok = True
    for name, (recs, want) in cases.items():
        got = rule1(recs)["branch"]
        good = got.startswith(want)
        ok &= good
        log("RULE1 SELFTEST %-24s want %-7s got %s -> %s" % (name, want, got[:40], "OK" if good else "FAIL"))
    if not ok:
        stop("INVESTIGATE", "rule (1) self-test failed")
    return ok


def run_measure():
    global XD, YD, XF, YF, XA, YA
    assert torch.backends.cuda.matmul.allow_tf32 is False, "rev 2.7 L82: D/A/F and readouts at TF32 off"
    log("TF32 %s | phase readouts: D/A/F draws, s_A, F scores, CG, products, rho_hat_32" % torch.backends.cuda.matmul.allow_tf32)
    RES.setdefault("tf32_phases", []).append(["readouts", torch.backends.cuda.matmul.allow_tf32])
    gD_, gF_, gA_ = (torch.Generator(device=DEV).manual_seed(s) for s in (SEED_D, SEED_F, SEED_A))
    XD, YD = ys.draw(N, gD_)
    XF, YF = ys.draw(NF, gF_)
    XA, YA = ys.draw(NA, gA_)
    log("sets drawn: D %d F %d A %d" % (N, NF, NA))
    if MODE in ("smoke", "scale"):
        states = (150,) if SMOKE else tuple(sorted(MUON_STATES.keys() - {160}))
        recs = []
        for k in states:
            recs.append(readout1(k))
            RES["readout1"] = recs
            dump()
        RES["rule1"] = rule1(recs)
        if SMOKE:
            RES["rule1_selftest"] = rule1_selftest()
        log("RULE (1): %s" % RES["rule1"]["branch"] + ("  [SMOKE: not usable]" if SMOKE else ""))
        log("PRED (1) proposer: eta*_B 0.5-2 at k<=300, 1-4 late; rule (1) (u)35 (a)25 (b-mem)15 (b-op)5 (c)20 | tm4 (record): "
            "(u)35 (c)30 (a)20 (b-mem)10 (b-op)5 | tm5 rev 2.6 (contract L85-L92): as listed there; non-finite losses 0")
    if MODE in ("smoke", "ehat"):
        ks = (150,) if SMOKE else RAT_STATES
        per_k = {}
        for k in ks:
            rm = readout2_state(k, "Mu")
            rs = readout2_state(k, "SOAP")
            per_k[k] = (rm, rs)
            RES.setdefault("readout2", []).extend([rm, rs])
            dump()
        if SMOKE:
            rm, rs = per_k[150]
            RES["rule2"] = {"branch": "not read (smoke: one k)", "k150": rule2_k(150, rm, rs)}
            log("rule (2) not read (smoke: one k); per-k contrasts above exercise the code path")
        else:
            RES["rule2"] = rule2(per_k)
            log("RULE (2): %s" % RES["rule2"]["branch"])
        log("PRED (2) proposer: c2_op(Mu) 0.1-0.5, c2_op(SOAP) 0.2-0.6; rule (2) (u2)35 (same)45 (op-Mu)10 (op-SOAP)10 | tm4 "
            "(rev 2.3, record): (same)35 (u2)40 (op-SOAP)15 (op-Mu)10")


def main():
    global POOL, XD, YD, XF, YF, XA, YA
    torch.backends.cuda.matmul.allow_tf32 = False                     # rev 2.7 L82 (KG2): the default for D/A/F and every readout
    RES["tf32"] = torch.backends.cuda.matmul.allow_tf32
    RES["prov_start"] = provenance()
    log("D1 %s | device %s | TF32 %s | N %d NF %d NA %d CG %d snaps %s | commit %s clean %s" % (
        MODE, DEV, RES["tf32"], N, NF, NA, CGIT, SNAPS, RES["prov_start"]["commit"][:10], RES["prov_start"]["bench_tree_clean"]))
    want = os.environ.get("YPOOL_MD5") if SMOKE else POOL_MD5         # smoke on CPU without YPOOL_MD5: not checked (CPU draw)
    RES["pool_md5"] = {"got": None, "pinned": POOL_MD5, "checked_against": want}
    rc = 0
    try:
        try:                                                          # TF32POOL M2: bso.make_pool_at draws at TF32 on, md5 as
            with tf32(True, "reference: POOL = bso.make_pool_at"):    # gpu_replay_test.py L33; rev 2.7 L80-L81
                POOL, pinfo = bso.make_pool_at(K_RUN, True, want)
            RES["pool_md5"].update(got=pinfo["md5"], flags=pinfo["flags"])
        except bso.PoolMD5Mismatch as e_:                             # its column-0 line 'POOL MD5 MISMATCH: got .. want ..
            RES["pool_md5"].update(got=e_.args[0]["md5"], flags=e_.args[0]["flags"])   # INVESTIGATE' is printed (M4)
            stop("POOL MD5 MISMATCH", "pool md5 %s != %s (rev 2.7 L81); no replay, no readout" % (e_.args[0]["md5"], want))
        if RES["stop"]:
            pass                                                      # POOL MD5 MISMATCH: no replay, no readout; complete stays False
        elif MODE == "repro":
            with tf32(True, "reference: replay 150 -> 160"):           # rev 2.7 L80
                dmax, rel = replay(150, 160, 160)
            RES["repro"] = {"max_abs": dmax, "rel": rel, "tol_max_abs": 1e-6}
            RES["repro"]["criterion"] = "max |diff| <= 1e-6 ABSOLUTE (stricter than the RUN PLAN's 1e-6 rel; fails safe) (cam S4)"
            if dmax <= 1e-6:
                log("replay 150 -> 160 reproduces: max |diff| %.3g (abs), rel %.3g" % (dmax, rel))
            else:
                stop("REPLAY DOES NOT REPRODUCE", "150 -> 160 max |diff| %.3g > 1e-6" % dmax)
            RES["complete"] = True
        else:
            try:
                run_measure()
                RES["complete"] = True
            except ProjectorResidual:                                 # stop recorded and printed; complete stays False, rc 9
                pass
    finally:
        RES["prov_end"] = provenance()
        if RES["prov_end"]["md5"] != RES["prov_start"]["md5"]:
            RES["flags"].append("PROVENANCE CHANGED during the run")
        else:
            log("PROVENANCE UNCHANGED")
        RES["flops"] = {"F": FL["F"], "flops": FL["F"] * bso.F_FWD, "convention": "matrix products, F = one forward on a batch of B"}
        RES["seconds"] = time.time() - T0
        if DEV == "cuda":                                             # cam S6: GPU memory on a shared login GPU
            RES["cuda_max_memory_allocated_GB"] = torch.cuda.max_memory_allocated() / 1e9
            log("GPU max memory allocated %.2f GB" % RES["cuda_max_memory_allocated_GB"])
        dump()
    if RES["stop"] or "PROVENANCE CHANGED during the run" in RES["flags"]:
        rc = 9
    else:
        if MODE == "repro":
            log("D1 REPRO OK (replay 150 -> 160: max |diff| %.3g abs)" % RES["repro"]["max_abs"])   # after PROVENANCE (cam fix 2)
        else:
            log({"smoke": "D1 SMOKE OK", "scale": "D1 SCALE OK", "ehat": "D1 EHAT OK"}[MODE]
                + ("  [SMOKE: not usable]" if SMOKE else ""))
    log("DONE %.0fs flops %.3g -> %s" % (RES["seconds"], RES["flops"]["flops"], OUT))
    return rc


POOL = XD = YD = XF = YF = XA = YA = None
if __name__ == "__main__":
    sys.exit(main())
