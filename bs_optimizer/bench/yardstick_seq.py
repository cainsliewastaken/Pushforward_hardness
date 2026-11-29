#!/usr/bin/env python
"""Many-outputs test setting (2026-11-25): a small transformer on token sequences, loss arbitrary through its output Hessian.

Why: the earlier bench (yardstick_mo.py) had at most 64 outputs per sample, dense layers and as many batch rows as weights.  Here:
  * outputs per sample = T positions x O output units (default 32 x 256 = 8192);
  * weights shared across positions (embedding, attention, per-token MLP, read-out);
  * many more weights than samples in a batch.

Model (student and teacher, same architecture, different seeds): token embedding + learned position embedding, YNB blocks of
[single-head causal attention, tanh MLP of width 4 d], LayerNorm without parameters before each sub-block and before the read-out.

Loss (env YLOSS), always written as  mean over samples and positions of  l(z, target),  z the O read-out values of a position:
  ce   cross-entropy of softmax(z) against the next token.  Data: sequences sampled from the teacher (its logits times YTEMP).
       Output Hessian H = diag(p) - p p^T = S^T S with S = diag(sqrt p)(I - 1 p^T); residual r = (p - y) / sqrt p, S^T r = p - y.
  mse  0.5 |z - y|^2, y = teacher's z + noise of sd YNOISE on every output; tokens uniform at random.  H = I, S = I, r = z - y.
Floor (the best reachable held-out loss): ce: the teacher's own cross-entropy on the held-out sequences; mse: O * YNOISE^2 / 2.

This file: the setting, the published SOAP (unmodified class) and Adam with swept settings.  Every step a fresh batch of YB sequences;
linear decay of the rate to zero over the K steps.  Held-out loss every YEVAL steps on YHO sequences.
Printed per setting: first evaluated step from which (held-out loss - floor) stays at or below 1 / 0.3 / 0.1 / 0.03 times the floor,
and (mean held-out loss of the last 3 evaluations) / floor  (1.00 is the best possible; lower is better).
Usage: yardstick_seq.py K        env: YLOSS YSEED YT YV YO YD YNB YB YTEMP YNOISE YOPT (soap|adam) YLR YB1 YB2 YPF
"""
import itertools
import math
import os
import sys
import time
import torch

T0 = time.time()
DEV = "cuda" if torch.cuda.is_available() else "cpu"
E = lambda n, d: os.environ.get(n, d)
LOSS = E("YLOSS", "ce")
SEED = int(E("YSEED", "5"))
T, V, D, NB, B = int(E("YT", "32")), int(E("YV", "256")), int(E("YD", "48")), int(E("YNB", "2")), int(E("YB", "32"))
O = V if LOSS == "ce" else int(E("YO", "256"))
TEMP, NOISE = float(E("YTEMP", "4")), float(E("YNOISE", "0.1"))
HO, EVAL = int(E("YHO", "512")), int(E("YEVAL", "10"))
MASK = torch.full((T, T), float("-inf"), device=DEV).triu(1)


def init(seed):
    g = torch.Generator().manual_seed(seed)
    r = lambda *s: (torch.randn(*s, generator=g) / math.sqrt(s[-1])).to(DEV)
    p = {"emb": torch.randn(V, D, generator=g).to(DEV), "pos": (0.5 * torch.randn(T, D, generator=g)).to(DEV)}
    for b in range(NB):
        for n in ("q", "k", "v", "o"):
            p["b%d.%s" % (b, n)] = r(D, D)
        p["b%d.w1" % b], p["b%d.c1" % b] = r(4 * D, D), torch.zeros(4 * D, device=DEV)
        p["b%d.w2" % b], p["b%d.c2" % b] = r(D, 4 * D), torch.zeros(D, device=DEV)
    p["head"], p["hb"] = r(O, D), torch.zeros(O, device=DEV)
    return p


def ln(h):
    h = h - h.mean(-1, keepdim=True)
    return h / (h.pow(2).mean(-1, keepdim=True) + 1e-6).sqrt()


def fwd(p, x):
    """x: (..., T) tokens -> (..., T, O) read-out values"""
    h = p["emb"][x] + p["pos"]
    for b in range(NB):
        a = ln(h)
        att = torch.softmax((a @ p["b%d.q" % b].T) @ (a @ p["b%d.k" % b].T).transpose(-1, -2) / math.sqrt(D) + MASK, -1)
        h = h + (att @ (a @ p["b%d.v" % b].T)) @ p["b%d.o" % b].T
        m = ln(h)
        h = h + torch.tanh(m @ p["b%d.w1" % b].T + p["b%d.c1" % b]) @ p["b%d.w2" % b].T + p["b%d.c2" % b]
    return ln(h) @ p["head"].T + p["hb"]


TEACH = init(1000 + SEED)
gs = torch.Generator(device=DEV).manual_seed(555 + 1000 * (SEED - 5))


@torch.no_grad()
def draw(n, gen):
    """a batch: tokens x (n, T) and targets.  ce: x has T + 1 sampled tokens, input x[:, :T], target x[:, 1:].  mse: target fields."""
    if LOSS == "mse":
        x = torch.randint(0, V, (n, T), generator=gen, device=DEV)
        return x, fwd(TEACH, x) + NOISE * torch.randn(n, T, O, generator=gen, device=DEV)
    x = torch.zeros(n, T + 1, dtype=torch.long, device=DEV)
    x[:, 0] = torch.randint(0, V, (n,), generator=gen, device=DEV)
    for t in range(T):
        pr = torch.softmax(TEMP * fwd(TEACH, x[:, :T])[:, t], -1)
        x[:, t + 1] = torch.multinomial(pr, 1, generator=gen)[:, 0]
    return x[:, :T], x[:, 1:]


def loss_fn(z, y):
    if LOSS == "mse":
        return 0.5 * ((z - y) ** 2).sum(-1).mean()
    return torch.nn.functional.cross_entropy(z.reshape(-1, O), y.reshape(-1))


gh = torch.Generator(device=DEV).manual_seed(77 + SEED)
XH, YH = draw(HO, gh)
with torch.no_grad():
    FLOOR = float(loss_fn(TEMP * fwd(TEACH, XH), YH)) if LOSS == "ce" else O * NOISE ** 2 / 2


@torch.no_grad()
def held(p):
    return float(loss_fn(fwd(p, XH), YH))


def run(K, make_opt, label):
    gs.manual_seed(555 + 1000 * (SEED - 5))
    # YEMBSCALE: multiply the STUDENT's embedding and position tables by this at the start.  Both feed a normalisation layer, so the
    # network's function is unchanged; only the size of those tensors' entries changes (control of section 32).
    es_ = float(E("YEMBSCALE", "1"))
    p = {k: (v.clone() * (es_ if k in ("emb", "pos") else 1.0)).requires_grad_(True) for k, v in init(SEED).items()}
    if es_ != 1.0:
        label += " emb,pos x%g" % es_
    opt, lr0 = make_opt(list(p.values()))
    hl = []
    VR, cprev, pold = float(E("YVR", "0")), None, None
    # YWEMA = weight of a running average of the WEIGHTS; the held-out loss is then evaluated at the averaged weights (section 23).
    # YDECAY = share of the run over which the rate is constant before it falls linearly to zero (0 = linear decay from the start).
    WE, HOLD, pe = float(E("YWEMA", "0")), float(E("YDECAY", "0")), None
    if WE > 0 or HOLD > 0:
        label += " weight-average=%g constant-share=%g" % (WE, HOLD)
    if VR > 0:
        label += " corrected-average weight=%g" % VR
    for k in range(1, K + 1):
        x, y = POOL[0][(k - 1) * B:k * B], POOL[1][(k - 1) * B:k * B]
        for gq in opt.param_groups:
            gq["lr"] = lr0 * min(1.0, (1 - (k - 1) / K) / max(1 - HOLD, 1e-9))
        opt.zero_grad()
        loss_fn(fwd(p, x), y).backward()
        if VR > 0:
            # CORRECTED AVERAGE of the gradient (section 22): c_k = ghat_k(w_k) + (1 - VR) * (c_{k-1} - ghat_k(w_{k-1})), the batch of
            # step k evaluated at the current AND the previous weights (two gradient passes per step); c_k replaces the gradient
            # handed to the optimizer.  Unbiased for the true gradient at w_k whatever VR (no lag).
            g = [v.grad.detach().clone() for v in p.values()]
            if cprev is not None:
                gold = torch.autograd.grad(loss_fn(fwd(pold, x), y), list(pold.values()))
                g = [gi + (1 - VR) * (ci - oi) for gi, ci, oi in zip(g, cprev, gold)]
                for v, ci in zip(p.values(), g):
                    v.grad.copy_(ci)
            cprev = g
            pold = {kk: v.detach().clone().requires_grad_(True) for kk, v in p.items()}
        opt.step()
        if WE > 0:
            with torch.no_grad():
                if pe is None:
                    pe = {kk: v.detach().clone() for kk, v in p.items()}
                else:
                    wk = min(WE, 1 - 1 / k)          # plain mean of all iterates until the window fills
                    for kk, v in p.items():
                        pe[kk].mul_(wk).add_(v.detach(), alpha=1 - wk)
        if k % EVAL == 0:
            hl.append(held(pe if WE > 0 else p))
            if not math.isfinite(hl[-1]):
                break
    def stay(m):
        lv = FLOOR * (1 + m)
        if not hl or not (hl[-1] <= lv):
            return ">%d" % K
        return str(EVAL * (max([i + 1 for i, h in enumerate(hl) if not (h <= lv)] or [0]) + 1))
    end = sum(hl[-3:]) / max(len(hl[-3:]), 1) / FLOOR if hl and math.isfinite(hl[-1]) else float("nan")
    print("%-52s : %s ; end %.4f  [%.0fs]" % (label, " / ".join(stay(m) for m in (1, 0.3, 0.1, 0.03)), end, time.time() - T0), flush=True)
    return end


def run_soapc(K, lr0, nu_rel, b1, pw, label, b2=0.95):
    """Rule SOAPC: the published SOAP's basis and first moment, unchanged (the SOAP object is stepped with rate 0, so it only keeps
    its statistics, its basis Q and its first moment in that basis); the division by sqrt(v) is replaced by a division by the
    CURVATURE along each of SOAP's directions plus a damping:
        step = -rate * Q [ m_hat / (h + nu)^pw ] Q^T ,   nu = nu_rel x (mean of h over all weights),
        h = running average (bias-corrected) of mean_i (u_i . q)^2 over the sequences of the batch,
        u_i the gradient of a second backward pass seeded with S^T v_i, v_i random signs on all outputs (several_outputs_step.md, 16.1):
        unbiased for q^T M q, M the generalised Gauss-Newton matrix, whatever the number of outputs and for either loss.
    The probe pass is made every YHE steps (default 4) on the current batch; the average has weight b2^YHE on the past per refresh.
    Cost against SOAP: one extra backward pass with per-sequence gradients every YHE steps, and their rotation into SOAP's basis.
    Like SOAP's own v, h is not re-expressed when SOAP refreshes its basis."""
    from torch.func import vmap, grad
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in init(SEED).items()}
    names = list(p)
    opt = SOAP(list(p.values()), lr=0.0, betas=(b1, b2), precondition_frequency=int(E("YPF", "10")), weight_decay=0.0)
    gv = torch.Generator(device=DEV).manual_seed(999 + SEED)
    f = lambda q, xi, si: (fwd(q, xi[None])[0] * si).sum()
    Kw = sum(v.numel() for v in p.values())
    HE = int(E("YHE", "4"))
    bh = b2 ** HE
    hs, hb, hl, t, nu = {}, {}, [], 0, 0.0
    for k in range(1, K + 1):
        x, y = POOL[0][(k - 1) * B:k * B], POOL[1][(k - 1) * B:k * B]
        opt.zero_grad()
        loss_fn(fwd(p, x), y).backward()
        opt.step()
        if (k - 1) % HE == 0:
            pd = {n: v.detach() for n, v in p.items()}
            with torch.no_grad():
                z = fwd(pd, x)
                v = (torch.randint(0, 2, z.shape, generator=gv, device=DEV) * 2 - 1).to(z.dtype)
                if LOSS == "mse":
                    seed = v / math.sqrt(T)
                else:
                    pr = torch.softmax(z, -1)
                    sv = pr.sqrt() * v
                    seed = (sv - pr * sv.sum(-1, keepdim=True)) / math.sqrt(T)
            U = vmap(grad(f), in_dims=(None, 0, 0))(pd, x, seed)
            t += 1
            for n in names:
                Q = opt.state[p[n]]["Q"]
                u = U[n]
                if u.dim() == 3 and len(Q[0]) > 0:
                    u = torch.einsum("pa,ipd,db->iab", Q[0], u, Q[1])
                h = (u ** 2).mean(0)
                hs[n] = bh * hs[n] + (1 - bh) * h if n in hs else (1 - bh) * h
                hb[n] = hs[n] / (1 - bh ** t)
            nu = nu_rel * sum(float(h.sum()) for h in hb.values()) / Kw
        lr = lr0 * (1 - (k - 1) / K)
        with torch.no_grad():
            for n in names:
                st = opt.state[p[n]]
                if st["step"] == 0:
                    continue
                upd = (st["exp_avg"] / (1 - b1 ** st["step"])) / ((hb[n] + nu) ** pw * (nu / nu_rel) ** (1 - pw))   # scaled so that the rate means the same at mean curvature for every pw
                if upd.dim() == 2 and len(st["Q"][0]) > 0:
                    upd = st["Q"][0] @ upd @ st["Q"][1].T
                p[n].add_(upd, alpha=-lr)
        if k % EVAL == 0:
            hl.append(held(p))
            if not math.isfinite(hl[-1]):
                break

    def stay(m):
        lv = FLOOR * (1 + m)
        if not hl or not (hl[-1] <= lv):
            return ">%d" % K
        return str(EVAL * (max([i + 1 for i, h in enumerate(hl) if not (h <= lv)] or [0]) + 1))

    end = sum(hl[-3:]) / max(len(hl[-3:]), 1) / FLOOR if hl and math.isfinite(hl[-1]) else float("nan")
    print("%-52s : %s ; end %.4f  [%.0fs]" % (label, " / ".join(stay(m) for m in (1, 0.3, 0.1, 0.03)), end, time.time() - T0), flush=True)
    return end


def run_soaph(K, lr0, b1, kappa, label, b2=0.95):
    """SOAPH (several_outputs_step.md, section 25): the published SOAP, with a per-direction factor exp(s_k) on its step, driven by
    the correlation of consecutive gradients along each direction of its basis:
        step_t = -rate * Q [ exp(s) * m_hat / (sqrt(v_hat) + eps) ] Q^T ,
        a_k <- ba * a_k + (1 - ba) * ghat_{t,k} * mhat_{t-1,k} ,      s_k <- clip( s_k + kappa * a_k / v_hat_k , -SMAX, SMAX ) .
    ghat_t is the batch gradient at the weights reached by step t-1; with a fresh batch its noise is independent of mhat_{t-1}, so
    E[ghat_t mhat_{t-1}] has no squared-noise term.  Sign: positive = the gradient kept its direction after the step (step too
    small along k), negative = it flipped (too large).  It is minus the derivative of the loss at w_t with respect to s_k, up to the
    positive factor rate * exp(s_k) / sqrt(v_k): no model of the loss enters.  YSPOOL=1: a_k / v_k is replaced by its mean over 20
    groups of directions per tensor (by rank of v) before the update of s (less noise, coarser).
    SOAP itself is stepped at rate 0 (it only keeps Q, m, v)."""
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in init(SEED).items()}
    names = list(p)
    opt = SOAP(list(p.values()), lr=0.0, betas=(b1, b2), precondition_frequency=int(E("YPF", "10")), weight_decay=0.0)
    ba, SMAX, pool = float(E("YSBETA", "0.9")), float(E("YSMAX", "3")), int(E("YSPOOL", "0")); RC = float(E("YRCLIP", "1"))
    s = {n: torch.zeros_like(v) for n, v in p.items()}
    a = {n: torch.zeros_like(v) for n, v in p.items()}
    mprev, hl = None, []

    def rot(n, G):
        Q = opt.state[p[n]]["Q"]
        return Q[0].T @ G @ Q[1] if G.dim() == 2 and len(Q[0]) > 0 else G

    def back(n, G):
        Q = opt.state[p[n]]["Q"]
        return Q[0] @ G @ Q[1].T if G.dim() == 2 and len(Q[0]) > 0 else G

    for k in range(1, K + 1):
        x, y = POOL[0][(k - 1) * B:k * B], POOL[1][(k - 1) * B:k * B]
        opt.zero_grad()
        loss_fn(fwd(p, x), y).backward()
        opt.step()
        lr = lr0 * (1 - (k - 1) / K)
        with torch.no_grad():
            mnew = {}
            for n in names:
                st = opt.state[p[n]]
                if st["step"] == 0:
                    continue
                vhat = st["exp_avg_sq"] / (1 - b2 ** st["step"])
                mhat = st["exp_avg"] / (1 - b1 ** st["step"])
                if mprev is not None and n in mprev:
                    a[n].mul_(ba).add_(rot(n, p[n].grad) * rot(n, mprev[n]), alpha=1 - ba)
                    r = a[n] / (vhat + 1e-30)
                    if pool and r.numel() >= 400:
                        order = vhat.reshape(-1).argsort(descending=True)
                        rf = r.reshape(-1).clone()
                        for b_ in range(20):
                            ix = order[b_ * len(order) // 20:(b_ + 1) * len(order) // 20]
                            rf[ix] = rf[ix].mean()
                        r = rf.reshape(r.shape)
                    s[n].add_(kappa * r.clamp(-RC, RC)).clamp_(-SMAX, SMAX)
                mnew[n] = back(n, mhat)
                p[n].add_(back(n, s[n].exp() * mhat / (vhat.sqrt() + 1e-8)), alpha=-lr)
            mprev = mnew
        if k % EVAL == 0:
            hl.append(held(p))
            if not math.isfinite(hl[-1]):
                break

    def stay(m):
        lv = FLOOR * (1 + m)
        if not hl or not (hl[-1] <= lv):
            return ">%d" % K
        return str(EVAL * (max([i + 1 for i, h in enumerate(hl) if not (h <= lv)] or [0]) + 1))

    end = sum(hl[-3:]) / max(len(hl[-3:]), 1) / FLOOR if hl and math.isfinite(hl[-1]) else float("nan")
    # where the factor went: mean of s in the top tenth, the middle and the bottom tenth of the directions by v (weight matrices)
    tops, mids, bots = [], [], []
    for n in names:
        st = opt.state[p[n]]
        if p[n].dim() == 2 and st["step"] > 0:
            order = st["exp_avg_sq"].reshape(-1).argsort(descending=True)
            sf = s[n].reshape(-1)[order]
            m_ = len(sf)
            tops.append(sf[:m_ // 10]); mids.append(sf[m_ * 4 // 10:m_ * 6 // 10]); bots.append(sf[m_ * 9 // 10:])
    sm = lambda L: float(torch.cat(L).mean()) if L else float("nan")
    print("%-52s : %s ; end %.4f ; mean s in the top tenth / middle fifth / bottom tenth of directions by v: %+.2f / %+.2f / %+.2f  [%.0fs]"
          % (label, " / ".join(stay(m) for m in (1, 0.3, 0.1, 0.03)), end, sm(tops), sm(mids), sm(bots), time.time() - T0), flush=True)
    return end


def run_soapbs(K, lr0, b1, label, b2=0.95):
    """SOAP-BS (several_outputs_step.md, section 32): the published SOAP with one factor per tensor, set during training by projecting
    SOAP's own step onto the best step.  With u_t the normalised update of tensor t (C m_hat of the previous step, zero elsewhere),
    the step d(a) = -sum_t a_t u_t closest to the best step in the Gauss-Newton metric has  A a = b ,  A_ts = u_t^T M u_s ,
    b_t = g^T u_t  (frozen-kernel statement; section 32).  Estimated from the batch:
      b_t  every step:  ghat_t . u_t  (the new batch gradient with the previous step's averaged gradient: no squared-noise term),
           running mean with weight YBSB (0.99);
      A    every YBSN (10) steps: one forward-mode pass per tensor on the first YBSM (64) sequences of the batch,
           A_ts = sum over outputs of (J u_t) H (J u_s); running mean with weight 0.9.
    Then a = (A + ridge)^-1 b, the factor of tensor t is f_t = a_t / (sum b / sum A) (its step relative to the best single rate,
    so the rate and its schedule keep their meaning), clipped to [0.1, 20], smoothed in the logarithm (weight 0.8), and put on that
    tensor's step.  No strength constant.  Cost: one forward-mode pass per tensor on YBSM sequences every YBSN steps.
    The factors are printed at the end."""
    from torch.func import jvp
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer"))
    from soaph import SOAPH
    p = {k: v.clone().requires_grad_(True) for k, v in init(SEED).items()}
    names = list(p)
    nt = len(names)
    opt = SOAPH(list(p.values()), h_kappa=0.0, h_beta=0.0, lr=lr0, betas=(b1, b2), precondition_frequency=int(E("YPF", "10")), weight_decay=0.0)
    BN, BM, BB, START = int(E("YBSN", "10")), int(E("YBSM", "64")), float(E("YBSB", "0.99")), int(E("YBSSTART", "20"))
    HOLD = float(E("YDECAY", "0"))
    Ab = torch.zeros(nt, nt, dtype=torch.float64, device=DEV); bb = torch.zeros(nt, dtype=torch.float64, device=DEV)
    nA, nb_, sfac, hl = 0, 0, torch.zeros(nt, dtype=torch.float64, device=DEV), []
    b2b = torch.zeros(nt, dtype=torch.float64, device=DEV)
    # YBSTH = 1: EQUAL STEP RATIO PER TENSOR (section 31.6), no curvature pass.  For tensor t, with the step d = -c sum_s f_s u_s:
    #   b_t = g . u_t   (split-batch estimate, at the weights before the step)
    #   r_t = g' . u_t  (the next batch's gradient with the same u_t) = b_t - c (A f)_t  to second order
    #   theta_t = 1 - R_t / B_t  (R, B running means of r, b, weight YBSB) = c (A f)_t / b_t
    # All theta_t equal to the whole network's theta  <=>  f proportional to A^{-1} b: the coupled one-step optimum's SHAPE, with the
    # level left to the rate and its schedule.  Update per step: log f_t += (1 - YBSB) (log theta_all - log theta_t).
    TH = int(E("YBSTH", "0"))
    Rb = torch.zeros(nt, dtype=torch.float64, device=DEV); Pb = torch.zeros(nt, dtype=torch.float64, device=DEV)
    prevU, prevb = None, None

    def updates():   # u_t in weight space from the state BEFORE this step's update (m of the previous step)
        out = {}
        for n in names:
            st = opt.state[p[n]]
            if st.get("step", 0) < 1:
                return None
            u = (st["exp_avg"] / (1 - b1 ** st["step"])) / ((st["exp_avg_sq"] / (1 - b2 ** st["step"])).sqrt() + 1e-8)
            Q = st["Q"]
            out[n] = Q[0] @ u @ Q[1].T if u.dim() == 2 and len(Q[0]) > 0 else u
        return out

    for k in range(1, K + 1):
        x, y = POOL[0][(k - 1) * B:k * B], POOL[1][(k - 1) * B:k * B]
        for gq in opt.param_groups:
            gq["lr"] = lr0 * min(1.0, (1 - (k - 1) / K) / max(1 - HOLD, 1e-9))
        opt.zero_grad()
        # the batch in two halves: gradients gAh, gBh; the optimizer gets their mean (the full-batch gradient).
        # b_t = g . u_t for the direction ABOUT to be taken, u = C (b1 m_prev + (1 - b1) ghat): each half's gradient is paired with
        # the direction built from the OTHER half, so the batch noise is not squared (unbiased for g . C E[m]).
        hB = x.shape[0] // 2
        gAh = torch.autograd.grad(loss_fn(fwd(p, x[:hB]), y[:hB]), list(p.values()))
        gBh = torch.autograd.grad(loss_fn(fwd(p, x[hB:]), y[hB:]), list(p.values()))
        for v_, ga_, gb_ in zip(p.values(), gAh, gBh):
            v_.grad = 0.5 * (ga_ + gb_)
        with torch.no_grad():
            U = None
            if all(opt.state[p[n]].get("step", 0) >= 1 for n in names):
                U, bl = {}, []
                for i, n in enumerate(names):
                    st = opt.state[p[n]]
                    Q = st["Q"]
                    two = p[n].dim() == 2 and len(Q[0]) > 0
                    rotf = (lambda G_, Q=Q: Q[0].T @ G_ @ Q[1]) if two else (lambda G_: G_)
                    den = (st["exp_avg_sq"] / (1 - b2 ** st["step"])).sqrt() + 1e-8
                    ra, rb = rotf(gAh[i]), rotf(gBh[i])
                    mA, mB = b1 * st["exp_avg"] + (1 - b1) * ra, b1 * st["exp_avg"] + (1 - b1) * rb
                    bl.append(0.5 * ((ra * mB / den).sum() + (rb * mA / den).sum()))
                    u = (b1 * st["exp_avg"] + (1 - b1) * 0.5 * (ra + rb)) / den
                    U[n] = Q[0] @ u @ Q[1].T if two else u
                bnow = torch.stack(bl).double()
                if TH:
                    if prevU is not None:
                        rnow = torch.stack([(p[n].grad * prevU[n]).sum() for n in names]).double()
                        Rb.mul_(BB).add_(rnow, alpha=1 - BB); Pb.mul_(BB).add_(prevb, alpha=1 - BB)
                        if k >= START and float(Pb.sum()) > 0:
                            tot = 1 - float(Rb.sum()) / float(Pb.sum())
                            if tot > 0:
                                th = 1 - Rb / Pb.clamp_min(1e-300)
                                ok = (Pb > 0) & (th > 0)
                                dl = (math.log(tot) - th.clamp_min(1e-6).log()).clamp(-2.0, 2.0) * (1 - BB)
                                sfac.add_(torch.where(ok, dl, torch.zeros_like(dl))).clamp_(math.log(0.05), math.log(30.0))
                                for i, n in enumerate(names):
                                    st = opt.state[p[n]]
                                    if "h_s" in st:
                                        st["h_s"].fill_(float(sfac[i]))
                    prevU, prevb = U, bnow
                bb.mul_(BB).add_(bnow, alpha=1 - BB); nb_ += 1
                b2b.mul_(BB).add_(bnow ** 2, alpha=1 - BB)
        if U is not None and (k % BN == 0) and not TH:
            pd = {n: v.detach() for n, v in p.items()}
            xs = x[:BM]
            zero = {n: torch.zeros_like(pd[n]) for n in names}
            dzs = []
            for n in names:
                tg = dict(zero); tg[n] = U[n]
                z, dz = jvp(lambda q: fwd(q, xs), (pd,), (tg,))
                dzs.append(dz)
            with torch.no_grad():
                if LOSS == "mse":
                    hz = dzs
                else:
                    pr = torch.softmax(z, -1)
                    hz = [pr * (d_ - (pr * d_).sum(-1, keepdim=True)) for d_ in dzs]
                D1 = torch.stack([d_.reshape(-1) for d_ in dzs]).double()
                D2 = torch.stack([h_.reshape(-1) for h_ in hz]).double()
                A = (D1 @ D2.T) / (xs.shape[0] * T)
                A = 0.5 * (A + A.T)
                Ab.mul_(0.9).add_(A, alpha=0.1); nA += 1
                if k >= START:
                    Ah, bh = Ab / (1 - 0.9 ** nA), bb / (1 - BB ** nb_)
                    # NOISE (the fraction rule of the noisy best step, applied to the estimate of b): the running mean of b_t has
                    # variance se2; its signal share is w = b^2 / (b^2 + se2).  Each tensor is pulled toward the uniform factor
                    # with weight lam = (1 - w) / w on its own diagonal entry: a noisy tensor keeps SOAP's own step.
                    b2h = b2b / (1 - BB ** nb_)
                    se2 = (b2h - bh ** 2).clamp_min(0) * (1 - BB) / (1 + BB)
                    w = bh ** 2 / (bh ** 2 + se2 + 1e-300)
                    eta = float(bh.sum()) / float(Ah.sum())
                    if eta > 0:
                        dA = Ah.diagonal()
                        lam = ((1 - w) / w.clamp_min(1e-6)).clamp(0.05, 1e6)
                        a = torch.linalg.solve(Ah + torch.diag(lam * dA), bh + lam * dA * eta)
                        f = (a / eta).clamp(0.1, 20.0)
                        sfac.mul_(0.8).add_(f.log(), alpha=0.2)
                        for i, n in enumerate(names):
                            st = opt.state[p[n]]
                            if "h_s" in st:
                                st["h_s"].fill_(float(sfac[i]))
        opt.step()
        if k % EVAL == 0:
            hl.append(held(p))
            if not math.isfinite(hl[-1]):
                break

    def stay(m):
        lv = FLOOR * (1 + m)
        if not hl or not (hl[-1] <= lv):
            return ">%d" % K
        return str(EVAL * (max([i + 1 for i, h in enumerate(hl) if not (h <= lv)] or [0]) + 1))

    end = sum(hl[-3:]) / max(len(hl[-3:]), 1) / FLOOR if hl and math.isfinite(hl[-1]) else float("nan")
    print("%-52s : %s ; end %.4f  [%.0fs]" % (label, " / ".join(stay(m) for m in (1, 0.3, 0.1, 0.03)), end, time.time() - T0), flush=True)
    print("    factors at the end: " + " ; ".join("%s x%.2f" % (n, math.exp(float(sfac[i]))) for i, n in enumerate(names)), flush=True)
    return end


def run_tn(K, lr0, nu_rel, its, b1, label, b2=0.95):
    """REFERENCE rule TN (not a practical optimizer): at every step, solve  (M_batch + nu) d = m  approximately by YCG iterations of
    preconditioned conjugate gradients, M_batch the generalised Gauss-Newton matrix of the current batch (all outputs; one
    forward-mode and one reverse-mode pass per iteration), m SOAP's first moment (weight b1), preconditioner = rule SOAPC's
    1 / (h + nu) in SOAP's basis, nu = nu_rel x mean curvature per weight.  Step = -rate * d.  With 0 iterations this is SOAPC.
    It asks one question: does using the curvature that SOAP's basis does not hold (inside and between tensors) train faster here?"""
    from torch.func import vmap, grad, jvp, vjp
    sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
    from soap import SOAP
    p = {k: v.clone().requires_grad_(True) for k, v in init(SEED).items()}
    names = list(p)
    opt = SOAP(list(p.values()), lr=0.0, betas=(b1, b2), precondition_frequency=int(E("YPF", "10")), weight_decay=0.0)
    gv = torch.Generator(device=DEV).manual_seed(999 + SEED)
    f = lambda q, xi, si: (fwd(q, xi[None])[0] * si).sum()
    Kw = sum(v.numel() for v in p.values())
    HE = int(E("YHE", "4"))
    bh = b2 ** HE
    dot = lambda a, b: sum(float((a[n] * b[n]).sum()) for n in names)
    ax = lambda a, x, y: {n: a * x[n] + y[n] for n in names}
    hs, hb, hl, t, nu = {}, {}, [], 0, 0.0
    for k in range(1, K + 1):
        x, y = POOL[0][(k - 1) * B:k * B], POOL[1][(k - 1) * B:k * B]
        opt.zero_grad()
        loss_fn(fwd(p, x), y).backward()
        opt.step()
        pd = {n: v.detach() for n, v in p.items()}
        if (k - 1) % HE == 0:
            with torch.no_grad():
                z = fwd(pd, x)
                v = (torch.randint(0, 2, z.shape, generator=gv, device=DEV) * 2 - 1).to(z.dtype)
                if LOSS == "mse":
                    seed = v / math.sqrt(T)
                else:
                    pr = torch.softmax(z, -1)
                    sv = pr.sqrt() * v
                    seed = (sv - pr * sv.sum(-1, keepdim=True)) / math.sqrt(T)
            U = vmap(grad(f), in_dims=(None, 0, 0))(pd, x, seed)
            t += 1
            for n in names:
                Q = opt.state[p[n]]["Q"]
                u = U[n]
                if u.dim() == 3 and len(Q[0]) > 0:
                    u = torch.einsum("pa,ipd,db->iab", Q[0], u, Q[1])
                h = (u ** 2).mean(0)
                hs[n] = bh * hs[n] + (1 - bh) * h if n in hs else (1 - bh) * h
                hb[n] = hs[n] / (1 - bh ** t)
            nu = nu_rel * sum(float(h.sum()) for h in hb.values()) / Kw
        if opt.state[p[names[0]]]["step"] > 0:
            Qs = {n: opt.state[p[n]]["Q"] for n in names}
            two = lambda n: p[n].dim() == 2 and len(Qs[n][0]) > 0
            rot = lambda n, G: Qs[n][0].T @ G @ Qs[n][1] if two(n) else G
            back = lambda n, G: Qs[n][0] @ G @ Qs[n][1].T if two(n) else G
            pc = lambda d: {n: back(n, rot(n, d[n]) / (hb[n] + nu)) for n in names}

            def op(d):
                z, dz = jvp(lambda q: fwd(q, x), (pd,), (d,))
                if LOSS == "ce":
                    pr = torch.softmax(z, -1)
                    dz = pr * (dz - (pr * dz).sum(-1, keepdim=True))
                return ax(nu, d, vjp(lambda q: fwd(q, x), pd)[1](dz / (x.shape[0] * T))[0])

            with torch.no_grad():
                m = {n: back(n, opt.state[p[n]]["exp_avg"] / (1 - b1 ** opt.state[p[n]]["step"])) for n in names}
            d = pc(m)
            if its > 0:
                r = ax(-1.0, op(d), m)
                zv = pc(r)
                pv = zv
                rz = dot(r, zv)
                for _ in range(its):
                    Ap = op(pv)
                    al = rz / dot(pv, Ap)
                    d = ax(al, pv, d)
                    r = ax(-al, Ap, r)
                    zv = pc(r)
                    rzn = dot(r, zv)
                    pv = ax(rzn / rz, pv, zv)
                    rz = rzn
            lr = lr0 * (1 - (k - 1) / K)
            with torch.no_grad():
                for n in names:
                    p[n].add_(d[n], alpha=-lr)
        if k % EVAL == 0:
            hl.append(held(p))
            if not math.isfinite(hl[-1]):
                break

    def stay(mm):
        lv = FLOOR * (1 + mm)
        if not hl or not (hl[-1] <= lv):
            return ">%d" % K
        return str(EVAL * (max([i + 1 for i, h in enumerate(hl) if not (h <= lv)] or [0]) + 1))

    end = sum(hl[-3:]) / max(len(hl[-3:]), 1) / FLOOR if hl and math.isfinite(hl[-1]) else float("nan")
    print("%-52s : %s ; end %.4f  [%.0fs]" % (label, " / ".join(stay(mm) for mm in (1, 0.3, 0.1, 0.03)), end, time.time() - T0), flush=True)
    return end


def main():
    K = int(sys.argv[1])
    global POOL
    gs.manual_seed(555 + 1000 * (SEED - 5))
    chunks = [draw(min(1024, K * B - a), gs) for a in range(0, K * B, 1024)]          # every setting sees the same K batches
    POOL = (torch.cat([c[0] for c in chunks]), torch.cat([c[1] for c in chunks]))
    nfix = int(E("YFIX", "0"))
    if nfix:
        # FIXED training set of YFIX sequences, reused: every epoch is a fresh random order of the same sequences (many passes over
        # the data, as in ordinary training).  With YEVALTRAIN=1 the loss printed is the loss on that training set instead of the
        # held-out loss (it can go below the floor: the floor is for unseen data).
        gp_ = torch.Generator(device=DEV).manual_seed(4321)
        fx, fy = POOL[0][:nfix], POOL[1][:nfix]
        idx = torch.cat([torch.randperm(nfix, generator=gp_, device=DEV) for _ in range(K * B // nfix + 1)])[:K * B]
        POOL = (fx[idx], fy[idx])
        if E("YEVALTRAIN", ""):
            global XH, YH
            XH, YH = fx, fy
    P = sum(v.numel() for v in init(SEED).values())
    print("SETTINGS seq ; loss=%s YSEED=%d T=%d V=%d O=%d D=%d blocks=%d B=%d ; weights %d ; outputs per sample %d ; floor %.4f ; held-out loss at the start %.4f (over floor %.2f)"
          % (LOSS, SEED, T, V, O, D, NB, B, P, T * O, FLOOR, held(init(SEED)), held(init(SEED)) / FLOOR), flush=True)
    fl = lambda n, d: [float(a) for a in E(n, d).split(",")]
    opt = E("YOPT", "soap")
    if opt == "tn":
        for lr, nu, b1 in itertools.product(fl("YLR", "1"), fl("YNU", "1"), fl("YB1", "0.8")):
            run_tn(K, lr, nu, int(E("YCG", "8")), b1, "TN rate=%g nu=%g b1=%g iterations=%s" % (lr, nu, b1, E("YCG", "8")))
    elif opt == "soaphx":      # the EXACT class used on the Swin (soaph.py: published SOAP's step() plus three blocks; kappa 0 = SOAP bit for bit)
        sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
        sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer"))
        from soaph import SOAPH
        # YRHO: strength of the sqrt(v) damping f = 1/(1 + rho sqrt(v)/max sqrt(v)) (0 = off); YRHOK > 0: rho moved by the summed
        # consecutive-gradient signal (soaph.py).  The final rho is printed after each run.
        for lr, b1, ka, rho in itertools.product(fl("YLR", "0.04"), fl("YB1", "0.8"), fl("YKAPPA", "0.2,0.4"), fl("YRHO", "0")):
            box = []
            def mk(ps, lr=lr, b1=b1, ka=ka, rho=rho):
                o = SOAPH(ps, h_kappa=ka, h_beta=float(E("YSBETA", "0.9")), h_clip=float(E("YRCLIP", "1")), h_carry=int(E("YCARRY", "1")),
                          lr=lr, betas=(b1, 0.95), precondition_frequency=int(E("YPF", "10")), weight_decay=0.0)
                o.h_rho, o.h_rho_kappa = rho, float(E("YRHOK", "0")); o.h_pool = int(E("YPOOLX", "0")); o.h_norm = int(E("YNORM", "0")); o.h_pow = float(E("YPOW", "0")); o.h_pow_cap = float(E("YPCAP", "10")); o.h_rel = int(E("YREL", "0"))
                box.append(o)
                return o, lr
            run(K, mk, "SOAPHX rate=%g b1=%g kappa=%g rho0=%g rho_kappa=%s" % (lr, b1, ka, rho, E("YRHOK", "0")))
            if rho > 0:
                print("    final rho %.3g" % box[0].h_rho, flush=True)
            # CONTROL (section 31): is the gain per-tensor rates that could have been set by hand?  YFREEZE=1: after the run above,
            # take the mean of s per tensor at its end (or load a saved set, YSLOAD), and train the PUBLISHED SOAP again with those
            # factors FIXED (kappa 0), at the rates YFRLR, once at a constant rate and once with linear decay.  YSSAVE: save the set.
            if E("YFREEZE", ""):
                import json
                ps_ = [q_ for g_ in box[0].param_groups for q_ in g_["params"]]
                if E("YSLOAD", ""):
                    fac = json.load(open(E("YSLOAD", "")))
                else:
                    fac = [float(box[0].state[q_]["h_s"].mean()) if "h_s" in box[0].state[q_] else 0.0 for q_ in ps_]
                    if E("YSSAVE", ""):
                        json.dump(fac, open(E("YSSAVE", ""), "w"))
                sc = float(E("YFRSCALE", "1"))
                print("    frozen factors (mean s per tensor, times %g): %s" % (sc, " ".join("%+.2f" % (f_ * sc) for f_ in fac)), flush=True)
                for flr in fl("YFRLR", "0.02"):
                    for hold in ("1", "0"):
                        def mkf(ps, flr=flr):
                            o = SOAPH(ps, h_kappa=0.0, h_beta=0.0, lr=flr, betas=(b1, 0.95), precondition_frequency=int(E("YPF", "10")), weight_decay=0.0)
                            for q_, f_ in zip(ps, fac):
                                o.state[q_]["h_s"] = torch.full_like(q_, f_ * sc)
                            return o, flr
                        keep = os.environ.get("YDECAY", "")
                        os.environ["YDECAY"] = hold
                        run(K, mkf, "FROZEN per-tensor factors on published SOAP rate=%g b1=%g %s" % (flr, b1, "constant rate" if hold == "1" else "linear decay"))
                        if keep:
                            os.environ["YDECAY"] = keep
                        else:
                            os.environ.pop("YDECAY", None)
            if E("YSHOW", ""):
                # mean of s per weight matrix at the end (exp(mean s) = the factor the rule put on that tensor's step)
                names_ = list(init(SEED))
                ps_ = [q_ for g_ in box[0].param_groups for q_ in g_["params"]]
                print("    mean s per tensor: " + " ; ".join("%s %+.2f" % (n_, float(box[0].state[q_]["h_s"].mean())) for n_, q_ in zip(names_, ps_) if q_.dim() == 2 and "h_s" in box[0].state[q_]), flush=True)
    elif opt == "soapbs":
        for lr, b1 in itertools.product(fl("YLR", "0.02,0.03"), fl("YB1", "0.8")):
            run_soapbs(K, lr, b1, "SOAP-BS rate=%g b1=%g every=%s on=%s %s" % (lr, b1, E("YBSN", "10"), E("YBSM", "64"), "constant rate" if float(E("YDECAY", "0")) >= 1 else "linear decay"))
    elif opt == "soaph":
        for lr, b1, ka in itertools.product(fl("YLR", "0.03,0.05"), fl("YB1", "0.8"), fl("YKAPPA", "0.03,0.1")):
            run_soaph(K, lr, b1, ka, "SOAPH rate=%g b1=%g kappa=%g pool=%s" % (lr, b1, ka, E("YSPOOL", "0")))
    elif opt == "soapc":
        for lr, nu, b1, pw in itertools.product(fl("YLR", "0.1,0.3"), fl("YNU", "0.1"), fl("YB1", "0.8"), fl("YPW", "1")):
            run_soapc(K, lr, nu, b1, pw, "SOAPC rate=%g nu=%g b1=%g pw=%g" % (lr, nu, b1, pw))
    elif opt == "adam":
        for lr, b1 in itertools.product(fl("YLR", "0.001,0.003,0.01"), fl("YB1", "0.9")):
            run(K, lambda ps: (torch.optim.Adam(ps, lr=lr, betas=(b1, 0.999)), lr), "ADAM lr=%g b1=%g" % (lr, b1))
    else:
        sys.path.insert(0, os.path.join(os.environ["SCRATCH"], "swin_long24/code/optimizer/bench/third_party/soap"))
        from soap import SOAP
        for lr, b1, b2, pf in itertools.product(fl("YLR", "0.003,0.01,0.03"), fl("YB1", "0.9"), fl("YB2", "0.95"), [int(a) for a in E("YPF", "10").split(",")]):
            run(K, lambda ps: (SOAP(ps, lr=lr, betas=(b1, b2), precondition_frequency=pf, weight_decay=0.0), lr), "SOAP lr=%g b1=%g b2=%g pf=%d" % (lr, b1, b2, pf))
    print("DONE %.0fs" % (time.time() - T0), flush=True)


if __name__ == "__main__":
    main()
