#!/usr/bin/env python
"""bso.py -- the optimizer arms of ../DESIGN.md (draft 1, 2026-11-28) on the many-outputs transformer of yardstick_seq.py.

Model, data stream, held-out set and floor are imported unchanged from yardstick_seq.py (code reuse only).  Every arm is trained
from the same start on the same K batches (fresh batch each step, drawn from the teacher).  Logged every YEVAL steps: held-out
loss and cumulative flops.  Flops are counted analytically (see FLOPS below); memory is reported as weight-sized vectors of state.

Arms (env YARMS: a JSON list of dicts; every key optional, defaults in ARM0):
  opt      'bso' (this design) | 'soap' (the published SOAP class, unmodified) | 'adam' (torch.optim.Adam, unmodified, at its
           published defaults betas (0.9, 0.999), eps 1e-8, weight decay 0; only lr0 is read; A3 stage 1)
           | 'muon' (published SingleDeviceMuonWithAuxAdam, unmodified; lr0 = Muon rate, lr_aux = auxiliary Adam rate; P6; see run_muon)
  basis    'true'  factors from the true-label batch gradient (SOAP's statistics)
           'samp'  factors from the sampled-output gradient (unbiased for the Gauss-Newton matrix G, DESIGN Theorem O1)
  prec     'sqrtv' SOAP's 1/(sqrt(v)+eps)       'emp'  1/lambda, lambda from the true-label reading noise (free, biased: DESIGN 4)
           'gn'    1/lambda, lambda from sampled outputs (unbiased for diag G in the basis)
  gain     'const' heavy ball, weight b1        'pool' chi = 1 - sum(sigma2)/sum(nu2) per tensor at this step (DESIGN M3)
           'pi1'   chi per direction from time averages of sigma2 and nu2, averaged with the same gain rule one level up
                   (level-2 gain pooled per tensor, scale-free; DESIGN Q3 option 1)
           'ema'   chi per direction from fixed-weight averages (weight vema) of sigma2 and nu2 (control: an unexplained constant)
  lamavg   averaging of the lambda readings: 'pi1' | 'ema' (weight vema)
  trans    'none' | 'gnd' (G~ d in the basis, DESIGN M2 order 1, Gauss-Newton, diagonal) | 'exact' (batch gradient at the old weights)
  eta      'sched' lr0 * linear decay | 'jvp' c * eta*, eta* = -m.u / u^T G u (DESIGN O4), one Jacobian-vector product
  lr0, c, b1, b2, eps, vema, epsrel (floor on lambda relative to the tensor's max; 0 = none), pf (basis refresh interval),
  jvpe (eta* recomputed every jvpe steps), gne (sampled-output gradients every gne steps), decay (multiply eta by linear decay: 0/1)
Usage: bso.py K
"""
import json
import math
import os
import sys
import time

import torch
from torch.func import functional_call, jvp  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yardstick_seq as ys  # noqa: E402
import series  # noqa: E402

if os.environ.get("YDEV", "") and os.environ["YDEV"] != ys.DEV:   # device pinning (code audit P6/OH1v4): exit on a mismatch
    sys.exit("ABORT: YDEV=%s but yardstick_seq chose %s" % (os.environ["YDEV"], ys.DEV))

T0 = time.time()
E, DEV, LOSS = ys.E, ys.DEV, ys.LOSS
T, V, D, NB, B, O = ys.T, ys.V, ys.D, ys.NB, ys.B, ys.O
EVAL = ys.EVAL
assert B % 2 == 0

ARM0 = dict(opt="bso", basis="true", prec="sqrtv", gain="const", lamavg="pi1", trans="none", eta="sched", lr0=0.01, c=1.0,
            b1=0.9, b2=0.95, eps=1e-8, vema=0.95, epsrel=0.0, pf=10, jvpe=1, gne=1, decay=0, sb=0.95, k=4, lamsrc="emp")

# ---------------------------------------------------------------- flops
F_TOK = NB * (24 * D * D + 4 * T * D) + 2 * D * O        # forward flops per token (matrix products; attention scores and mix)
F_FWD = F_TOK * B * T                                     # one forward pass on the batch


def rot_flops(shape):
    if len(shape) != 2:
        return 0
    m, n = shape
    return 2 * m * m * n + 2 * m * n * n


def make_pool(K):
    ys.gs.manual_seed(555 + 1000 * (ys.SEED - 5))
    ch = [ys.draw(min(1024, K * B - a), ys.gs) for a in range(0, K * B, 1024)]
    return torch.cat([c[0] for c in ch]), torch.cat([c[1] for c in ch])


# TF32POOL (TF32POOL_code.md M1-M4, code_auditor:cam): on GPU the CE pool depends on the global TF32 flag at draw time (the
# teacher softmax feeds torch.multinomial).  make_pool above is unchanged; these helpers only read the flags, set-and-restore
# them, and hash the pool.  Nothing here draws random numbers or touches a model.
def pool_md5(pool):
    """M1: md5 of pool[0] (the input tokens), exactly as gpu_replay_test.py L33.  Tokens only: for MSE it does not cover pool[1]."""
    import hashlib
    return hashlib.md5(pool[0].cpu().numpy().tobytes()).hexdigest()


def tf32_flags():
    """M1: the flags that set fp32 matmul arithmetic (as d4_onestep.tf32_flags)."""
    return {"cuda.matmul.allow_tf32": bool(torch.backends.cuda.matmul.allow_tf32),
            "cudnn.allow_tf32": bool(torch.backends.cudnn.allow_tf32),
            "float32_matmul_precision": torch.get_float32_matmul_precision(),
            "NVIDIA_TF32_OVERRIDE": os.environ.get("NVIDIA_TF32_OVERRIDE", "unset"),
            "TORCH_ALLOW_TF32_CUBLAS_OVERRIDE": os.environ.get("TORCH_ALLOW_TF32_CUBLAS_OVERRIDE", "unset")}


class tf32_set:
    """M2: cuda.matmul and cudnn allow_tf32 = on (on: float32_matmul_precision 'high', the image default; off: 'highest') for one
    block; the previous precision and both flags are restored on exit, also on an exception."""
    def __init__(self, on):
        self.on = bool(on)

    def __enter__(self):
        self.prev = (torch.get_float32_matmul_precision(), bool(torch.backends.cuda.matmul.allow_tf32),
                     bool(torch.backends.cudnn.allow_tf32))
        torch.backends.cuda.matmul.allow_tf32 = self.on
        torch.backends.cudnn.allow_tf32 = self.on
        return self

    def __exit__(self, *a):
        torch.set_float32_matmul_precision(self.prev[0])
        torch.backends.cuda.matmul.allow_tf32 = self.prev[1]
        torch.backends.cudnn.allow_tf32 = self.prev[2]
        return False


class PoolMD5Mismatch(Exception):
    """M2/M4: raised by make_pool_at after it printed the column-0 stop line; the caller stops before using the pool."""


def make_pool_at(K, tf32, want_md5):
    """M2: make_pool(K) drawn under tf32_set(tf32), flags restored after; prints the md5 and the flags in effect at the draw, then
    - want_md5 given:  'POOL MD5 OK <md5>', or the column-0 stop line
                       'POOL MD5 MISMATCH: got <md5> want <want_md5> INVESTIGATE' (M4: INVESTIGATE is a gate stop word) and
                       raises PoolMD5Mismatch before the pool is returned;
    - want_md5 None:   only on CPU (TF32 acts only on GPU, so a CPU draw is a different stream): 'POOL MD5 NOT CHECKED (cpu)'.
    Returns (pool, info) with info = {"md5", "want", "flags"}."""
    if want_md5 is None and DEV != "cpu":
        raise ValueError("make_pool_at: a pool md5 must be given on %s (unchecked only on cpu)" % DEV)
    with tf32_set(tf32):
        fl = tf32_flags()
        pool = make_pool(K)
    got = pool_md5(pool)
    print("POOL MD5 %s (K %d) | TF32 FLAGS at the draw %s" % (got, K, fl), flush=True)
    info = {"md5": got, "want": want_md5, "flags": fl}
    if want_md5 is None:
        print("POOL MD5 NOT CHECKED (cpu)", flush=True)
    elif got != want_md5:
        print("POOL MD5 MISMATCH: got %s want %s INVESTIGATE" % (got, want_md5), flush=True)
        raise PoolMD5Mismatch(info)
    else:
        print("POOL MD5 OK %s" % got, flush=True)
    return pool, info


def sampled_vector(z, gen):
    """s with grad of (z*s).sum()/N = Psi^T s / N and E[s s^T] = output Hessian (mse: I; ce: diag p - p p^T)."""
    with torch.no_grad():
        if LOSS == "mse":
            return torch.randn(z.shape, generator=gen, device=DEV)
        pr = torch.softmax(z, -1)
        yy = torch.multinomial(pr.reshape(-1, O), 1, generator=gen).reshape(z.shape[:-1])
        return pr - torch.nn.functional.one_hot(yy, O).to(pr.dtype)


def uGu(p, x, u):
    """u^T G u on the batch x: (1/N) sum over points of dz^T H dz, dz = Psi u (forward-mode product)."""
    f = lambda q: ys.fwd(q, x)
    z, dz = jvp(f, (p,), (u,))
    N = z.shape[0] * z.shape[1]
    if LOSS == "mse":
        return float((dz ** 2).sum()) / N
    pr = torch.softmax(z, -1)
    return float(((pr * dz ** 2).sum(-1) - (pr * dz).sum(-1) ** 2).sum()) / N


class Basis:
    def __init__(self, shape):
        self.shape, self.two = shape, len(shape) == 2
        if self.two:
            m, n = shape
            self.L = torch.zeros(m, m, device=DEV)
            self.R = torch.zeros(n, n, device=DEV)
            self.QL = torch.eye(m, device=DEV)
            self.QR = torch.eye(n, device=DEV)

    def rot(self, X):
        return self.QL.T @ X @ self.QR if self.two else X

    def back(self, X):
        return self.QL @ X @ self.QR.T if self.two else X

    def accum(self, Gs, w):
        if self.two:
            for G in Gs:
                self.L.mul_(w).add_(G @ G.T, alpha=(1 - w) / len(Gs))
                self.R.mul_(w).add_(G.T @ G, alpha=(1 - w) / len(Gs))

    def refresh(self):
        """New eigenbases; returns (ML o ML, MR o MR) to carry diagonal states into the new basis (None for 1-D)."""
        if self.two:
            QLo, QRo = self.QL, self.QR
            self.QL = torch.linalg.eigh(self.L.double() + 1e-30 * torch.eye(self.L.shape[0], device=DEV, dtype=torch.float64))[1].float()
            self.QR = torch.linalg.eigh(self.R.double() + 1e-30 * torch.eye(self.R.shape[0], device=DEV, dtype=torch.float64))[1].float()
            ML, MR = self.QL.T @ QLo, QRo.T @ self.QR
            return ML * ML, MR * MR
        return None


def kurt(v):
    v = v.double()
    m2 = (v ** 2).mean()
    return float((v ** 4).mean() / m2 ** 2) if m2 > 0 else 3.0


def pi1_update(Xh, x, ratio_noise):
    """One level of the gain rule for a positive per-direction quantity: prior = last estimate (persistence), reading x,
    reading-noise variance / prior^2 = ratio_noise (a tensor or a float); level-2 gain pooled over the tensor, scale-free.
    Returns the new estimate and the gain used."""
    if Xh is None:
        return x.clone(), 1.0
    ok = Xh > 0                                  # directions with a positive prior estimate carry the pooled ratios
    if not bool(ok.any()):
        return x.clone(), 1.0
    rel = ((x - Xh)[ok] ** 2 / Xh[ok] ** 2).mean()
    rn = ratio_noise[ok].mean() if torch.is_tensor(ratio_noise) else torch.tensor(ratio_noise)
    kap = float((1 - rn / rel.clamp_min(1e-30)).clamp(0, 1)) if torch.isfinite(rel) and torch.isfinite(rn) else 1.0
    new = Xh + kap * (x - Xh)
    new[~ok] = x[~ok]                            # no positive prior: take the reading
    return new, kap


def run_bso(arm, K, pool, label):
    a = dict(ARM0, **arm)
    p = {k: v.clone() for k, v in ys.init(ys.SEED).items()}
    names = list(p.keys())
    bas = {k: Basis(p[k].shape) for k in names}
    st = {k: dict(m=torch.zeros_like(p[k]), v=None, lam=None, s2=None, n2=None, dprev=None) for k in names}
    gen = torch.Generator(device=DEV).manual_seed(4242 + ys.SEED)
    need_s = a["basis"] == "samp" or a["prec"] in ("gn", "gncap") or (a["trans"] == "gnd" and a["lamsrc"] == "gn")
    need_c = a["prec"] == "gncap"
    pold, eta_star, flops, hl, diag = None, None, 0.0, [], []
    mem = 1 + (1 if a["prec"] == "sqrtv" else 0) + (1 if a["prec"] in ("emp", "gn") + ("gncap",) or a["trans"] == "gnd" else 0) \
        + (2 if a["gain"] in ("pi1", "ema") else 0) + (1 if a["trans"] in ("gnd", "exact") else 0) + (1 if a["prec"] == "gncap" else 0)
    Bh = B // 2
    Nh = Bh * T
    for k in range(1, K + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        do_s = need_s and ((k - 1) % a["gne"] == 0)
        ga, gb, sa, sb, ca, cb, resid = {}, {}, {}, {}, {}, {}, 0.0
        for half, (xh, yh) in enumerate(((x[:Bh], y[:Bh]), (x[Bh:], y[Bh:]))):
            q = {kk: v.detach().requires_grad_(True) for kk, v in p.items()}
            z = ys.fwd(q, xh)
            L = ys.loss_fn(z, yh)
            resid += float(L.detach()) / 2
            if not math.isfinite(float(L.detach())):
                hl.append((k, flops, float("nan")))
                return hl, diag, mem
            g = torch.autograd.grad(L, list(q.values()), retain_graph=do_s)
            (ga if half == 0 else gb).update(dict(zip(names, g)))
            if do_s:
                sv = sampled_vector(z.detach(), gen)
                gs_ = torch.autograd.grad((z * sv).sum() / Nh, list(q.values()))
                (sa if half == 0 else sb).update(dict(zip(names, gs_)))
            if need_c and do_s:
                qc = {kk: v.detach().requires_grad_(True) for kk, v in p.items()}
                gc_ = torch.autograd.grad(series.source_surrogate(qc, xh, gen), list(qc.values()), allow_unused=True)
                (ca if half == 0 else cb).update({kk: (g_ if g_ is not None else torch.zeros_like(p[kk])) for kk, g_ in zip(names, gc_)})
                flops += 1.5 * F_FWD
        flops += 3 * F_FWD + (2 * F_FWD if do_s else 0)
        gfull = {kk: 0.5 * (ga[kk] + gb[kk]) for kk in names}
        # exact transport: batch gradient at the previous weights, same batch
        gold = None
        if a["trans"] == "exact" and pold is not None:
            q = {kk: v.detach().requires_grad_(True) for kk, v in pold.items()}
            gold = dict(zip(names, torch.autograd.grad(ys.loss_fn(ys.fwd(q, x), y), list(q.values()))))
            flops += 3 * F_FWD
        # basis refresh from the statistics up to the previous step (so the basis is fixed given I_{t-1}), then accumulate
        for kk in names:
            if k > 1 and (k - 1) % a["pf"] == 0:
                Ms = bas[kk].refresh()
                if Ms is not None:
                    flops += 10 * (p[kk].shape[0] ** 3 + p[kk].shape[1] ** 3) + 4 * (p[kk].shape[0] ** 3 + p[kk].shape[1] ** 3)
                    for key in ("lam", "s2", "n2", "v"):       # carry diagonal states into the new basis
                        if st[kk][key] is not None:
                            st[kk][key] = Ms[0] @ st[kk][key] @ Ms[1]
            src = [gfull[kk]] if a["basis"] == "true" else ([sa[kk], sb[kk]] if do_s else [])
            if src:
                bas[kk].accum(src, a["sb"])
                flops += len(src) * rot_flops(p[kk].shape)
        cvar = 1.0
        if LOSS == "mse":
            cvar = 2 * resid / O          # mean squared residual per output (for the 'emp' lambda)
        upd, chis, mfil, capq = {}, [], {}, {}
        for kk in names:
            b_, s_ = bas[kk], st[kk]
            R = lambda X: b_.rot(X)
            ra, rb = R(ga[kk]), R(gb[kk])
            gr = 0.5 * (ra + rb)
            sig2 = (ra - rb) ** 2 / 4            # reading-noise variance of the full-batch mean (DESIGN M3a, n infinite)
            nrot = 3
            # lambda estimate in the basis ('gn': sampled outputs; otherwise the true-label reading noise, also used by trans='gnd')
            lam_read, lam_noise = None, None
            if a["prec"] in ("gn", "gncap") or (a["trans"] == "gnd" and a["lamsrc"] == "gn"):
                if do_s:
                    s1, s2_ = Nh * R(sa[kk]) ** 2, Nh * R(sb[kk]) ** 2
                    nrot += 2
                    lam_read, lam_noise = 0.5 * (s1 + s2_), (s1 - s2_) ** 2 / 4
            elif a["prec"] == "emp" or a["trans"] == "gnd":
                lam_read = (B * T) * sig2 / cvar
                kq = kurt(ra - rb)
                lam_noise = max(kq - 1, 0.0) * lam_read ** 2
            if a["prec"] == "gncap" and do_s:        # source Gram diagonal in the basis (DESIGN O6), two readings (halves; C sums them)
                c1_, c2_ = R(ca[kk]) ** 2, R(cb[kk]) ** 2
                nrot += 2
                cread, cnoise = c1_ + c2_, (c1_ - c2_) ** 2
                if a["lamavg"] == "ema" or s_.get("cs") is None:
                    s_["cs"] = cread.clone() if s_.get("cs") is None else s_["cs"].mul_(a["vema"]).add_(cread, alpha=1 - a["vema"])
                else:
                    s_["cs"], _ = pi1_update(s_["cs"], cread, cnoise / s_["cs"].clamp_min(1e-30) ** 2)
            lam_prev = s_["lam"].clone() if s_["lam"] is not None else None   # transport uses the estimate before this batch
            if lam_read is not None:
                if a["lamavg"] == "ema" or s_["lam"] is None:
                    s_["lam"] = lam_read.clone() if s_["lam"] is None else s_["lam"].mul_(a["vema"]).add_(lam_read, alpha=1 - a["vema"])
                else:
                    s_["lam"], _ = pi1_update(s_["lam"], lam_read, lam_noise / s_["lam"].clamp_min(1e-30) ** 2)
            # transport (DESIGN M2)
            mprior = s_["m"]
            if a["trans"] == "gnd" and s_["dprev"] is not None:
                mprior = mprior + b_.back((lam_prev if lam_prev is not None else s_["lam"]) * R(s_["dprev"]))
                nrot += 2
            elif a["trans"] == "exact" and gold is not None:
                mprior = mprior + (gfull[kk] - gold[kk])
            mr = R(mprior)
            nu = gr - mr
            # gain (DESIGN M3)
            if a["gain"] == "const":
                s_["t"] = s_.get("t", 0) + 1
                newm_r = a["b1"] * mr + (1 - a["b1"]) * gr
                chi_mean = 1 - a["b1"]
            else:
                if a["gain"] == "pool":
                    chi = float((1 - sig2.sum() / (nu ** 2).sum().clamp_min(1e-30)).clamp(0, 1))
                elif a["gain"] == "ema":
                    if s_["s2"] is None:
                        s_["s2"], s_["n2"] = sig2.clone(), (nu ** 2).clone()
                    else:
                        s_["s2"].mul_(a["vema"]).add_(sig2, alpha=1 - a["vema"])
                        s_["n2"].mul_(a["vema"]).add_(nu ** 2, alpha=1 - a["vema"])
                    chi = (1 - s_["s2"] / s_["n2"].clamp_min(1e-30)).clamp(0, 1)
                else:   # pi1
                    d_ = ra - rb
                    k_s, k_n = kurt(d_), kurt(nu)
                    s_["s2"], _ = pi1_update(s_["s2"], sig2, max(k_s - 1, 0.0))
                    s_["n2"], _ = pi1_update(s_["n2"], nu ** 2, max(k_n - 1, 0.0))
                    chi = (1 - s_["s2"] / s_["n2"].clamp_min(1e-30)).clamp(0, 1)
                newm_r = mr + chi * nu
                chi_mean = float(chi.mean()) if torch.is_tensor(chi) else chi
            chis.append(chi_mean)
            s_["m"] = b_.back(newm_r)
            # preconditioner
            if a["prec"] == "sqrtv":
                s_["v"] = gr ** 2 if s_["v"] is None else s_["v"].mul_(a["b2"]).add_(gr ** 2, alpha=1 - a["b2"])
                t = s_.setdefault("tv", 0) + 1
                s_["tv"] = t
                vh = s_["v"] / (1 - a["b2"] ** t)
                pre = 1 / (vh.sqrt() + a["eps"])
                mh = newm_r / (1 - a["b1"] ** s_["t"]) if a["gain"] == "const" else newm_r
            else:
                lam = s_["lam"]
                if a["epsrel"] > 0:          # control: a floor (an unexplained constant)
                    pre = 1 / lam.clamp_min(max(a["epsrel"] * float(lam.max()), 1e-30))
                else:                        # pseudo-inverse (BS Theorem 5.6: null directions not moved), numerical rank
                    tol = max(p[kk].shape) * torch.finfo(lam.dtype).eps * float(lam.max())   # standard pinv tolerance
                    pre = torch.where(lam > tol, 1 / lam.clamp_min(1e-300), torch.zeros_like(lam))
                mh = newm_r / (1 - a["b1"] ** s_["t"]) if a["gain"] == "const" else newm_r
            if a["prec"] == "gncap":
                capq[kk] = (mh, s_["lam"], s_["cs"])
            else:
                upd[kk] = -b_.back(pre * mh)
            mfil[kk] = b_.back(mh)                 # the filtered gradient used for u (bias-corrected for const)
            nrot += 1
            nrot += 2
            flops += nrot * rot_flops(p[kk].shape)
        mu_ = float("nan")
        if capq:                                     # DESIGN O6: d_k = -g_k / (lam_k + mu c_k), mu from sum c d^2 = 1
            def csum(mu):
                tot = 0.0
                for kk, (g_, l_, c_) in capq.items():
                    den = l_ + mu * c_
                    tot += float(torch.where(den > 0, c_ * g_ ** 2 / den.clamp_min(1e-300) ** 2, torch.zeros_like(den)).sum())
                return tot
            mu_ = 0.0
            if csum(0.0) > 1:
                lo_, hi_ = 0.0, 1.0
                while csum(hi_) > 1:
                    hi_ *= 10
                for _ in range(60):
                    mid = 0.5 * (lo_ + hi_)
                    lo_, hi_ = (mid, hi_) if csum(mid) > 1 else (lo_, mid)
                mu_ = hi_
            for kk, (g_, l_, c_) in capq.items():
                den = l_ + mu_ * c_
                tol = max(p[kk].shape) * torch.finfo(den.dtype).eps * float(den.max())
                upd[kk] = -bas[kk].back(torch.where(den > tol, g_ / den.clamp_min(1e-300), torch.zeros_like(den)))
                flops += rot_flops(p[kk].shape)
        # rate
        rho_u = float("nan")
        if a["eta"] == "sched":
            eta = a["lr0"] * (1 - (k - 1) / K)
        elif a["eta"] == "line":
            # DESIGN O5: minimise the order-k line objective on [0, rho(u)), rho from the linearised sources; the first-order
            # term uses the filtered gradient (a_1 = m.u), the higher terms the batch residual [batch estimates].
            with torch.no_grad():
                zs, r_lin = series.taylor({kk: v.detach().double() for kk, v in p.items()}, {kk: v.double() for kk, v in upd.items()}, x, a["k"])
                rho_u = 1.0 / r_lin if r_lin > 0 else float("inf")
                corr = sum(float(((mfil[kk] - gfull[kk]) * upd[kk]).sum()) for kk in names)
                L0 = float(ys.loss_fn(zs[0], y))
                nphi = [0]
                def phi(e):
                    nphi[0] += 1
                    zz = zs[0] + sum(e ** j * zs[j] for j in range(1, len(zs)))
                    return float(ys.loss_fn(zz, y)) + e * corr - L0
                top = rho_u * (1 - 1e-3) if math.isfinite(rho_u) else 1e3 * max(eta_star or 1.0, 1e-3)
                grid = [top * 10 ** (-6 + 6 * i / 60) for i in range(61)]
                vals = []
                for g0 in range(0, len(grid), 8):       # batched evaluation of the grid
                    es = torch.tensor(grid[g0:g0 + 8], dtype=zs[0].dtype, device=DEV).view(-1, 1, 1, 1)
                    zz = zs[0].unsqueeze(0) + sum(es ** j * zs[j].unsqueeze(0) for j in range(1, len(zs)))
                    yy = y.unsqueeze(0).expand(es.shape[0], *y.shape)
                    if LOSS == "mse":
                        lv = 0.5 * ((zz - yy) ** 2).sum(-1).mean((1, 2))
                    else:
                        lv = torch.nn.functional.cross_entropy(zz.reshape(-1, O), yy.reshape(-1), reduction="none").view(es.shape[0], -1).mean(1)
                    nphi[0] += es.shape[0]
                    vals += [float(lv[i]) + float(es[i]) * corr - L0 for i in range(es.shape[0])]
                i0 = min(range(len(grid)), key=lambda i: vals[i])
                lo, hi = grid[max(i0 - 1, 0)], grid[min(i0 + 1, len(grid) - 1)]
                for _ in range(25):          # golden-section refinement
                    m1, m2 = lo + 0.382 * (hi - lo), lo + 0.618 * (hi - lo)
                    if phi(m1) < phi(m2):
                        hi = m2
                    else:
                        lo = m1
                eta_star = 0.5 * (lo + hi) if min(vals) < 0 else 0.0
            kq_ = a["k"]; att_share = 4 * T * D / (24 * D * D + 4 * T * D) * NB * (24 * D * D + 4 * T * D) / F_TOK
            flops += (1 + 2 * kq_) * F_FWD * (1 - att_share) + (kq_ + 1) * (kq_ + 2) / 2 * F_FWD * att_share + nphi[0] * (kq_ + 5) * B * T * O
            eta = a["c"] * eta_star
        else:
            if eta_star is None or (k - 1) % a["jvpe"] == 0:
                num = -sum(float((mfil[kk] * upd[kk]).sum()) for kk in names)
                den = uGu({kk: v.detach() for kk, v in p.items()}, x, upd)
                eta_star = num / den if den > 0 else 0.0
                flops += 3 * F_FWD
            eta = a["c"] * eta_star * ((1 - (k - 1) / K) if a["decay"] else 1.0)
        if E("YDBG", ""):
            un = math.sqrt(sum(float((upd[kk] ** 2).sum()) for kk in names))
            lams = [st[kk]["lam"] for kk in names if st[kk]["lam"] is not None]
            print("  dbg mu=%.3g rho=%.3g k=%d eta=%.3g |u|=%.3g |eta u|=%.3g lam min/max %s chi %.3g" % (mu_, rho_u, k, eta, un, eta * un, ("%.2g/%.2g" % (min(float(l.min()) for l in lams), max(float(l.max()) for l in lams))) if lams else "-", sum(chis) / len(chis)), flush=True)
        if a["trans"] == "exact":
            pold = {kk: v.detach().clone() for kk, v in p.items()}
        with torch.no_grad():
            for kk in names:
                d = eta * upd[kk]
                p[kk] = p[kk] + d
                st[kk]["dprev"] = d
        if k % EVAL == 0:
            h = ys.held(p)
            hl.append((k, flops, h))
            diag.append((k, eta, sum(chis) / len(chis)))
            if not math.isfinite(h):
                break
    return hl, diag, mem


def run_soap(arm, K, pool, label):
    a = dict(ARM0, **arm)
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    opt = SOAP(list(p.values()), lr=a["lr0"], betas=(a["b1"], a["b2"]), weight_decay=0.0, precondition_frequency=a["pf"])
    hl, flops = [], 0.0
    shapes = [v.shape for v in p.values()]
    for k in range(1, K + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = a["lr0"] * (1 - (k - 1) / K)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        flops += 3 * F_FWD + sum(4 * rot_flops(s) for s in shapes)
        if k == 1 or k % a["pf"] == 0:
            flops += sum((10 if k == 1 else 4) * (s[0] ** 3 + s[1] ** 3) for s in shapes if len(s) == 2)
        if k % EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            hl.append((k, flops, h))
            if not math.isfinite(h):
                break
    return hl, [], 2


def run_adam(arm, K, pool, label):
    """Published torch.optim.Adam (A3 stage 1), in the same loop as run_soap: same start, batches, linear decay and evaluation.
    Flops by run_soap's convention (matrix products only; elementwise optimizer arithmetic and evaluation not counted): 3 F_FWD
    per step.  State: exp_avg and exp_avg_sq, 2P."""
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    opt = torch.optim.Adam(list(p.values()), lr=arm["lr0"], betas=(0.9, 0.999), eps=1e-8, weight_decay=0.0)
    hl, flops = [], 0.0
    for k in range(1, K + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        for g in opt.param_groups:
            g["lr"] = arm["lr0"] * (1 - (k - 1) / K)
        opt.zero_grad()
        ys.loss_fn(ys.fwd(p, x), y).backward()
        opt.step()
        flops += 3 * F_FWD
        if k % EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            hl.append((k, flops, h))
            if not math.isfinite(h):
                break
    return hl, [], 2


# ---------------------------------------------------------------- P6: published Muon (contract active/inbox/2026-11-30_P6-muon-rev6.1.md)
# The published file, read only and unmodified; its md5 is checked at import (charter §4, C6).  The class is SingleDeviceMuonWithAuxAdam
# (muon.py:228); MuonWithAuxAdam (muon.py:138) calls torch.distributed in step() (muon.py:195-208) and is not used.
MUON_DIR = os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/muon")   # gate form; pinned in EXTERNAL.json
MUON_MD5 = "94073fa1508c12445c0ffe369281d84b"
MUON_MOMENTUM = 0.95                       # published default (muon.py:238); Nesterov and ns_steps 5 are fixed inside muon_update (:34)
AUX_BETAS, AUX_EPS = (0.8, 0.95), 1e-10    # published example (muon.py:159), passed explicitly: overrides the class default betas (:244)
AUX_BY_NAME = ("emb", "pos", "head")       # 2-D tensors routed to the auxiliary Adam BY NAME (published guidance muon.py:55-57, 152-155)
DIV_RISE = 3.0                             # stated detection setting (contract): held-out above 3x its own minimum so far
MUON_EXTRA = {}                            # per-arm extra fields for the result json (filled by run_muon, merged by main)


def import_muon():
    import hashlib
    f = os.path.join(MUON_DIR, "muon.py")
    got = hashlib.md5(open(f, "rb").read()).hexdigest()
    if got != MUON_MD5:
        raise RuntimeError("muon.py md5 %s != pinned %s (%s): not the published file" % (got, MUON_MD5, f))
    if MUON_DIR not in sys.path:
        sys.path.insert(0, MUON_DIR)
    import muon
    assert os.path.abspath(muon.__file__) == os.path.abspath(f), muon.__file__
    return muon


def muon_split(p):
    """(Muon names, aux names): Muon on the hidden 2-D block matrices; emb, pos, head (by name) and every non-2-D tensor to aux Adam."""
    mk = [k for k, v in p.items() if v.ndim == 2 and k not in AUX_BY_NAME]
    ak = [k for k in p if k not in mk]
    want = {"b%d.%s" % (b, n) for b in range(NB) for n in ("q", "k", "v", "o", "w1", "w2")}
    assert set(mk) == want, "parameter split differs from the contract: %s" % sorted(set(mk) ^ want)
    return mk, ak


def ns_flops(shape):
    """5 quintic Newton-Schulz iterations (muon.py:24-27) on an m x n matrix, m <= n (transposed if rows > cols, :18-19):
    per iteration A = X X^T 2m^2 n, A @ A 2m^3, B @ X 2m^2 n."""
    m, n = sorted(shape)
    return 5 * (4 * m * m * n + 2 * m ** 3)


def muon_build(p, arm, mu):
    """The optimizer exactly as run_muon builds it (also used by muon_replay.py).  Group keys are exactly those the class asserts
    (muon.py:240, 247); weight decay 0 on both groups."""
    mk, ak = muon_split(p)
    opt = mu.SingleDeviceMuonWithAuxAdam([
        dict(params=[p[k] for k in mk], lr=arm["lr0"], momentum=MUON_MOMENTUM, weight_decay=0, use_muon=True),
        dict(params=[p[k] for k in ak], lr=arm["lr_aux"], betas=AUX_BETAS, eps=AUX_EPS, weight_decay=0, use_muon=False)])
    return opt, mk, ak


def muon_set_lr(opt, arm, k, K):
    """linear decay to 0 over K (as F1c, AF3), the decayed rate set on BOTH groups at every step"""
    dec = 1 - (k - 1) / K
    for g in opt.param_groups:
        g["lr"] = (arm["lr0"] if g["use_muon"] else arm["lr_aux"]) * dec


def muon_state(k, p, opt, mk, ak):
    """everything the next step depends on, besides the batch (pool index k, i.e. batch k+1 next) and the schedule (arm, K)"""
    c = lambda t: t.detach().cpu().clone()
    st = {"k": k, "params": {n: c(p[n]) for n in p}, "momentum_buffer": {}, "exp_avg": {}, "exp_avg_sq": {}, "adam_step": {}}
    for n in mk:
        if opt.state[p[n]]:
            st["momentum_buffer"][n] = c(opt.state[p[n]]["momentum_buffer"])
    for n in ak:
        s = opt.state[p[n]]
        if s:
            st["exp_avg"][n], st["exp_avg_sq"][n], st["adam_step"][n] = c(s["exp_avg"]), c(s["exp_avg_sq"]), int(s["step"])
    return st


def muon_save(sdir, k, p, opt, mk, ak, meta):
    import hashlib
    f = os.path.join(sdir, "state_%05d.pt" % k)
    assert not os.path.exists(f), "state file exists (never overwritten): %s" % f
    torch.save(dict(muon_state(k, p, opt, mk, ak), **meta), f)
    return [k, os.path.basename(f), hashlib.md5(open(f, "rb").read()).hexdigest()]


def run_muon(arm, K, pool, label):
    """Published Muon (SingleDeviceMuonWithAuxAdam, unmodified), in the loop of run_adam: same start, batches, linear decay over K
    (both groups) and evaluation.  arm: lr0 = the Muon rate lr_M, lr_aux = the auxiliary Adam rate.
    Flops by run_soap's convention (matrix products only; elementwise optimizer work, incl. Muon's momentum and Nesterov blend,
    and evaluation not counted): 3 F_FWD + the Newton-Schulz products of every Muon matrix, per step.
    Saved states (YSTATE set): every EVAL steps and at k = 0, one file per save, md5s in the result json.
    Divergence detection (contract): batch loss or held-out non-finite, or held-out above DIV_RISE x its own minimum so far; the
    first one is recorded (k_div, reason, the step of the minimum).  As run_adam, the run stops only at a non-finite held-out."""
    if os.environ.get("YDEV", "") != DEV:                     # Muon arms REQUIRE the device to be stated (YDEV=cuda on runner lanes)
        sys.exit("ABORT: run_muon needs YDEV (cpu or cuda) equal to the device in use (%s); got '%s'" % (DEV, os.environ.get("YDEV", "")))
    mu = import_muon()
    p = {k: v.clone().requires_grad_(True) for k, v in ys.init(ys.SEED).items()}
    opt, mk, ak = muon_build(p, arm, mu)
    nsf = sum(ns_flops(p[k].shape) for k in mk)
    step_flops = 3 * F_FWD + nsf
    sdir = E("YSTATE", "")
    if sdir:
        sdir = os.path.abspath(os.path.join(sdir, "lr%g_aux%g" % (arm["lr0"], arm["lr_aux"])))
        os.makedirs(sdir, exist_ok=True)
    meta = dict(arm=arm, K=K, loss=LOSS, seed=ys.SEED, pool_md5=pool_md5(pool), tf32_flags=tf32_flags())   # TF32POOL M1
    saved = [muon_save(sdir, 0, p, opt, mk, ak, meta)] if sdir else []
    hl, flops, hmin, kmin, div = [], 0.0, float("inf"), None, None
    for k in range(1, K + 1):
        x, y = pool[0][(k - 1) * B:k * B], pool[1][(k - 1) * B:k * B]
        muon_set_lr(opt, arm, k, K)
        opt.zero_grad()
        L = ys.loss_fn(ys.fwd(p, x), y)
        L.backward()
        if div is None and not math.isfinite(float(L.detach())):
            div = dict(k_div=k, reason="batch loss non-finite (at the weights after step %d)" % (k - 1), k_min=kmin, hmin=hmin)
        opt.step()
        flops += step_flops
        if sdir and k % EVAL == 0:
            saved.append(muon_save(sdir, k, p, opt, mk, ak, meta))
        if k % EVAL == 0:
            with torch.no_grad():
                h = ys.held({kk: v.detach() for kk, v in p.items()})
            hl.append((k, flops, h))
            if div is None and not math.isfinite(h):
                div = dict(k_div=k, reason="held-out non-finite", k_min=kmin, hmin=hmin)
            elif div is None and h > DIV_RISE * hmin:
                div = dict(k_div=k, reason="held-out %.6g above %g x its minimum %.6g (step %d)" % (h, DIV_RISE, hmin, kmin),
                           k_min=kmin, hmin=hmin)
            if math.isfinite(h) and h < hmin:
                hmin, kmin = h, k
            if not math.isfinite(h):
                break
    Pm, Pa = sum(p[k].numel() for k in mk), sum(p[k].numel() for k in ak)
    MUON_EXTRA[label] = dict(loss=LOSS, seed=ys.SEED, K=K, muon_md5=MUON_MD5, cls="SingleDeviceMuonWithAuxAdam",
                             split=dict(muon=mk, aux=ak), shapes={k: list(v.shape) for k, v in p.items()},
                             settings=dict(momentum=MUON_MOMENTUM, nesterov="fixed True in muon_update", ns_steps="fixed 5 in muon_update",
                                           muon_weight_decay=0, aux_betas=list(AUX_BETAS), aux_eps=AUX_EPS, aux_weight_decay=0,
                                           schedule="linear decay to 0 over K, both groups"),
                             flops_per_step=step_flops, ns_flops_per_step=nsf, diverged=div, state_dir=sdir or None, states=saved,
                             state_floats=dict(muon_momentum=Pm, aux_moments=2 * Pa))
    return hl, [], (Pm + 2 * Pa) / (Pm + Pa)


def main():
    K = int(sys.argv[1])
    pool = make_pool(K)
    pinfo = dict(pool_md5=pool_md5(pool), tf32_flags=tf32_flags())     # TF32POOL M1: the pool and the flags it was drawn under
    print("POOL MD5 %s (K %d) | TF32 FLAGS at the draw %s" % (pinfo["pool_md5"], K, pinfo["tf32_flags"]), flush=True)
    P = sum(v.numel() for v in ys.init(ys.SEED).values())
    print("SETTINGS bso ; loss=%s seed=%d T=%d V=%d O=%d D=%d blocks=%d B=%d K=%d ; weights %d ; floor %.4f ; F(batch fwd) %.3g"
          % (LOSS, ys.SEED, T, V, O, D, NB, B, K, P, ys.FLOOR, F_FWD), flush=True)
    arms = json.loads(E("YARMS", "[{}]"))
    out = E("YOUT", "")
    res = []
    for arm in arms:
        label = " ".join("%s=%s" % (kk, vv) for kk, vv in arm.items())
        fn = {"soap": run_soap, "adam": run_adam, "muon": run_muon}.get(arm.get("opt"), run_bso)
        hl, diag, mem = fn(arm, K, pool, label)
        end = sum(h for _, _, h in hl[-3:]) / max(len(hl[-3:]), 1) / ys.FLOOR if hl else float("nan")
        print("ARM %-90s : end/floor %.4f ; flops %.3g ; state %dP  [%.0fs]" % (label, end, hl[-1][1] if hl else 0, mem, time.time() - T0), flush=True)
        if diag:
            print("    eta,chi at 10%%/50%%/100%%: %s" % " | ".join("%.3g,%.3g" % (diag[i][1], diag[i][2])
                                                             for i in (len(diag) // 10, len(diag) // 2, len(diag) - 1)), flush=True)
        res.append(dict(arm=arm, hl=hl, diag=diag, mem=mem, end=end))
        res[-1].update(MUON_EXTRA.pop(label, {}))      # P6: Muon arms only (split, settings, flops, divergence record, saved states)
        if out:
            json.dump(dict(floor=ys.FLOOR, P=P, F=F_FWD, res=res, **pinfo), open(out, "w"))
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
