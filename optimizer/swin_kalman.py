"""swin_kalman.py (Swin chat, 2026-10-16): a copy of the code behind the fork's best run ($SCRATCH/swin_dec, swin_rewind.py at
e551ea1 + its uncommitted decay_step), with one addition, --kq_kalman (Kalman-filtered momentum for --kq_step adam / reg):
  the momentum C is the Kalman estimate of each mode's gradient, C <- C + K (g - C), with ONE gain K per layer:
    fixed   K = --kal_k (the measured steady-state optimum on SOAP's late trajectory is about 1/6: horizon ~6 steps)
    adapt   K starts at --kal_k0 and is adapted to whiten the innovations e = g - C: K <- K exp(eta <e_t, e_t-1> / <e_t, e_t>)
            (smoothed); lagging (too small K) gives positively correlated innovations, over-reacting gives negative ones.
  m = C / (1 - prod (1 - K)) (bias correction for the zero start); the step is Adam's m / sqrt(v) as before. One extra tensor
  per weight (the previous innovation, bf16) for adapt. Everything else is the fork's code, unchanged.
Data parallel (2026-10-16): under torchrun (WORLD_SIZE > 1, plain KronQ path only) every rank draws the same global batch as the
  single-GPU run and takes its slice; the local loss is scaled by (local / global batch), so per-row output gradients are the
  single-GPU ones, and the gradients are summed over ranks (= the global-batch gradient). Statistics rows per rank: --stats_rows / W.
  KronQLM averages the factors over ranks and splits the eigen-refreshes; the rest of the step is replicated. Rank 0 writes.

Original docstring:
TEST COPY of swin_study.py (2026-10-16, decay/mechanism chat) with weight checkpoints and the REWIND test for early commitment:
  --ckpt_dir D --ckpt_at 0.1,0.2,0.3   save the initial parameters (step 0) and the parameters at those fractions of the run
  --rewind D,STEP,ALPHA               start from W0 + ALPHA (W_STEP - W0) (every parameter, gains included; fresh optimizer state) and
                                      train steps STEP+1 .. --steps on the same schedule; waits for the checkpoint to appear
Diagnosis of the late-training floor (2026-10-16):
  --kq_step adam        KronQ's basis and statistics, but the step in the basis is Adam's m_hat / (sqrt(v_hat) + eps) (b1 0.9, --adam_b2);
                        the second moment is kept in KronQLM's per-mode multiplier slot (moved between bases by squared overlaps)
  --dec_plain G / --dec_sel G   TEST decays on KronQ weights except q, k: plain decoupled, or curvature-selective in KronQ's basis
                        (mode rate G / (1 + lam / lam_med), applied every --dec_every steps); both follow the lr schedule
  --kq_step reg         Adam's step in KronQ's basis plus a sign step weighted continuously toward low-curvature modes,
                        w = 1 / (1 + (lam / lam_med)^p), scaled to --reg_r times the Adam step per layer (class KronQReg)
  --kq_probe emp        output-side factor from the real loss gradient (residual-weighted, as SOAP's) instead of the random-sign probe
  --kq_step pm          per-mode KronQ, no multipliers (class KronQPM): stiff top --pm_stiff of modes get a long-horizon Adam step;
                        the bulk gets --pm_bulk sign | gn | gn_noise (only curvature ranks and ratios are used, no absolute scale)
  --kq_null 1           remove the per-head QK-norm null directions from the q and k steps
  --kq_step long        multipliers from a long-horizon hypergradient: current gradient against the EMA of past steps (--kq_hz H,
                        default 50 steps) instead of the previous step alone (class KronQLong)
  --kq_step adamu       the learned multipliers on top of Adam's step: exp(u) m_hat / (sqrt(v_hat) + eps), u by KronQ's hypergradient
                        with this step as the previous push; v in fp32, moved between bases as for adam (2x2 cell, 2026-10-16)
  --kq_ceil_late F      from fraction F of the run the multiplier ceiling falls linearly from u_clamp to 0 at the end
  --kq_ushrink H        multipliers shrink toward 1 with half-life H steps (u <- u 2^(-1/H) every step)
  --kq_ureset N         multipliers reset to 1 (u = 0) every N steps
  --lr_pow P            lr decays as (1 - t/T)^P after warmup (P = 1 linear)
  --twin 1 --twin_lr LR --twin_dir D   carry a shadow of the other optimizer (SOAP for KronQ, KronQ for SOAP) along this trajectory:
                        both updates from the same weights and gradient each step, only the primary's applied; saves |d|, |d|, cos per
                        tensor and both updates in KronQ's basis by curvature decile per layer every step; full weights, gradient,
                        both updates and both optimizers' full state (KronQ: bases, eigenvalues, momentum, u; SOAP: Q, GG, moments)
                        at steps 1-100, every 10 to 1000, every 100 after
  --kq_log_mult N       log what the learned multipliers reward (class MultLog): u against signal-to-noise, curvature rank and the
                        step's payoff 1, 10 and 50 steps later, at steps 50, 100, 200 and every N
SOAP ablations (2026-10-16): --soap_b1 B (first-moment beta, source 0.95); --soap_block N (G G^T masked to diagonal blocks of N before
  every eigenbasis computation, as KronQ's 256 blocks); --wd 0 and --grad_clip 0 switch off the decay and the clipping
Everything else is swin_study.py as of commit 3b7feb9 (the Swin chat's file, not edited).

Swin transformer on full-resolution 2D turbulence: KronQ (llm/kronq_lm.KronQLM, the main optimizer's method on any Linear / Conv2d
network) against AdamW, with KronQ's decay schedules (2026-10-15).

Model: swin_turb.SwinTransformer2D (ported from Flop_Constrained_Temporal_Scaling), shape by --embed/--depth or by the aspect-ratio
search from a FLOP target (--flops, forward FLOPs of one evaluation; or --budget, the source's forward FLOPs / dt with dt = lead *
0.01). Data: the 256x256 trajectory streamed from the HDF5 (whole chunks in shuffled order into a rolling buffer, as
scale_study --turb_h5; train frames 20000-420000, validation and rollout from 420000). Target: the increment over --lead frames
divided by its std YSC, so the network is an Euler step x + YSC * net(x) (the source's Euler wrapper with a fixed scale). The
reported val is the mean squared error of that normalised increment, the same quantity as scale_study's turbulence val.
KronQ: every Linear and Conv2d (patch / position embeddings, q k v proj, MLP, head) gets the KronQ step; the RMSNorm gains get AdamW
at --lr_adam. Squared-loss Gauss-Newton probe (random +-1 output signs), lam_scale 2 / outputs as kronq_main. Decay per step at peak
lr: tied (follows lr), cut (tied, zero from --decay_cut of the run), constcut (constant, zero from --decay_cut).
Baselines (grad clip 1, decoupled decay --wd in torch's convention, none on gains / biases): adamw (betas 0.9 / 0.999, the source's);
soap and muon (bench/third_party, unmodified; settings as bench/cifar.py; Muon on the block matrices, AdamW at --lr_adam on the
embeddings, head, gains and biases).
Schedule: linear warmup over --warmup steps, then linear decay to 0.

  python swin_study.py --opt kronq --budget 35e9 --steps 3000 --lr 1e-4 --wd_abs 1e-2 --out OUT.jsonl
"""
import argparse, json, math, os, queue, subprocess, sys, threading, time
import torch.distributed as dist
import numpy as np, torch, torch.nn.functional as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _d in ('llm', 'bench/third_party/soap', 'bench/third_party/muon'): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), _d))
import swin_turb as SW
from kronq_lm import KronQLM
import kronq_lm
from kronm_main import swapped


class KronQAdam(KronQLM):
    """KronQLM with Adam's step in the Kronecker basis (diagnosis only): D = m_hat / (sqrt(v_hat) + eps) on live modes; v lives in L.u."""
    def __init__(self, *args, b2=0.95, eps=1e-8, **kw):
        super().__init__(*args, **kw); self.b2, self.eps = b2, eps
        nL = len(self.layers); self._kl = 0
        self._kg = [KAL['k0'] if KAL['mode'] == 'adapt' else KAL['k']] * nL; self._kprod = [1.0] * nL
        self._eprev = [None] * nL; self._ac = [0.0] * nL; self._bc = [1e-30] * nL; self._gprev = [None] * nL
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max(); gf = g.float()
            if KAL['mode']:                                   # Kalman-filtered momentum, one gain per layer
                l = self._kl % nL; self._kl += 1; gobs = gf; skip = False
                if KAL.get('pair') and self.t > KAL['pstart']:  # slow part (after --kal_start; early training has no flip): non-overlapping pair averages cancel a component that flips sign
                    gp = self._gprev[l]                       # each step; the filter updates every second step (independent noise per pair)
                    if gp is None or not has_prev:
                        self._gprev[l] = gf.to(torch.bfloat16)
                        skip = self._kprod[l] < 1.0           # running: wait for the partner; first ever step: start from g
                    else:
                        gobs = 0.5 * (gf + gp.float()); self._gprev[l] = None
                if not skip:
                    e = gobs - C.float(); K = self._kg[l]
                    if KAL['mode'] == 'adapt':
                        if has_prev and self._eprev[l] is not None:
                            self._ac[l] = 0.9 * self._ac[l] + 0.1 * float((e * self._eprev[l].float()).sum())
                            self._bc[l] = 0.9 * self._bc[l] + 0.1 * float((e * e).sum())
                            K = min(1.0, max(KAL['kmin'], K * math.exp(KAL['eta'] * self._ac[l] / self._bc[l]))); self._kg[l] = K
                        self._eprev[l] = e.to(torch.bfloat16)
                    C.copy_((C.float() + K * e).to(C.dtype)); self._kprod[l] *= (1 - K)
                m = C.float() / (1 - self._kprod[l] + 1e-12)
            else:
                C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); m = C.float() / (1 - b1 ** max(self.t, 1))
            v = u.float().mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); u.copy_(v.to(u.dtype))
            t = max(self.t, 1); D = m / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)
            return torch.where(live, D, torch.zeros_like(D))
        self._upd = upd
        for L in self.layers: L.u.zero_()

    def _push(self, L, g):
        t = max(self.t, 1); v = L.u.float()
        bc = (1 - self._kprod[self.layers.index(L)] + 1e-12) if KAL['mode'] else (1 - 0.9 ** t)
        return (L.C.float() / bc) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)

    def step(self, lr=None):
        self._kl = 0
        with swapped(kronq_lm, self._upd): super().step(lr)

class KronQReg(KronQAdam):
    """Regression + exploration (TEST, 2026-10-16; --kq_step reg): Adam's step in KronQ's basis (KronQAdam: m_hat / sqrt(v_hat)) plus a
    sign step weighted continuously toward the low-curvature modes, w_k = 1 / (1 + (lam_k / lam_med)^p) (lam_med: the layer's median
    live curvature, recomputed at each basis refresh; only ratios of KronQ's lam are used), scaled per layer to r times the norm of
    the Adam step (--reg_r r, --reg_p p). r = 0 is KronQAdam. Run with --kq_probe emp for the residual-weighted basis."""
    def __init__(self, *args, r=0.0, p=1.0, **kw):
        super().__init__(*args, **kw); self.r, self.p = r, p; self._w = [None] * len(self.layers); self._k = 0
        base = self._upd
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1
            D = base(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol)
            if self.r <= 0: return D
            if self._w[l] is None or not has_prev:
                lam = Se[:, None] * Ae[None, :]; live = lam > reltol * lam.max(); lv = lam[live].float()
                med = torch.quantile(lv[torch.randperm(len(lv), device=lv.device)[:200000]], 0.5)
                self._w[l] = torch.where(live, 1.0 / (1.0 + (lam / med).clamp_min(0) ** self.p), torch.zeros_like(lam))
            E = self._w[l] * torch.sign(C.float())
            return D + self.r * (D.norm() / (E.norm() + 1e-30)) * E
        self._upd = upd

    def step(self, lr=None):
        self._k = 0; super().step(lr)


class KronQKal2(KronQAdam):
    """Second-order Kalman momentum (TEST, 2026-10-16, Swin chat; --kq_kalman order2). Adam's step m / sqrt(v) in KronQ's basis, with m
    the Kalman estimate C of each mode's gradient, filtered per curvature group (deciles of lam = s_i a_j among the layer's live modes,
    thresholds recomputed at every basis refresh; no per-mode state beyond KronQAdam's C and v):
      predict   g_pred = C + c_g h,  h = -lr_{t-1} lam D_{t-1}   (Taylor: g(w + dw) = g(w) + H dw + O(|dw|^2), H ~ c_g lam in the basis;
                D_{t-1} is rebuilt from C and v before they are updated; skipped on refresh steps)
                c_g >= 0 by EMA least squares of (g - C) on h, used as c_g max(R2_g, 0) (no prediction where it explains nothing)
      noise     R_g = mean over the group of (g_A - g_B)^2, the split-half difference of the gradient over even / odd ranks
                (data parallel, even world size); the batch noise of g itself
      gain      innovation e = g - g_pred; Var(e) = P_prior + R (Mehra) -> P_prior = max(V_g - R_g, 1e-3 R_g), K_g = P_prior / (P_prior + R_g)
                clamped to [--kal_kmin, 1]; Q_g = max(P_prior - P_post_prev, 0) is the drift the prediction did not capture
      trust     (--kal_trust eps > 0) stage error rho_g = sqrt(Q_g) / rms(c_g h): unpredicted change per step over the predicted one
                (Theorem 16's relative remainder along the step); rho ~ alpha, so the group's step multiplier s_g is moved toward
                eps / rho_g (factor clipped to [0.95, 1.05] per step, s_g in [1/4, 4]); only where rms(c_g h) > 1e-3 rms(g)
    Early training (steps <= --kal_start): the statistics are collected and the gain K_g is used, but no prediction and no trust
    (the early trajectory is unstable; c_g and rho_g are not trusted there). F (the predicted change) is tracked throughout.
    All statistics are EMAs (--kal_beta) of group means, kept on the GPU (no host syncs in the step)."""
    G = 10
    def __init__(self, *args, beta=0.9, trust=0.0, start=500, **kw):
        super().__init__(*args, **kw); nL = len(self.layers); self.beta, self.trust, self.start = beta, trust, start
        self._kprod = [0.0] * nL                                       # no bias correction: C starts at the first gradient
        self._st = [None] * nL; self.gdiff = None
        def S(x, grp):                                               # group sums (bins 0..G-1; dead modes in bin G)
            return torch.zeros(self.G + 1, device=x.device).index_add_(0, grp.reshape(-1), x.reshape(-1).float())[:self.G]
        def ema(old, new): return old.mul_(self.beta).add_(new, alpha=1 - self.beta)
        def at(x, grp, fill): return torch.cat([x, x.new_full((1,), fill)])[grp]      # per-group value at each mode (dead modes: fill)
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._kl % nL; self._kl += 1; L = self.layers[l]; gf = g.float(); t = max(self.t, 1)
            lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max(); st = self._st[l]; dev = g.device
            first = st is None
            if first:
                z = lambda: torch.zeros(self.G, device=dev)
                st = self._st[l] = dict(num=z(), den=z(), r_res=z(), r_dg=z(), R=z(), V=z(), Ppost=z(), Q=z(), F=z(), c=z(), r2=z(),
                                        K=torch.ones(self.G, device=dev), s=torch.ones(self.G, device=dev), lr_prev=torch.zeros((), device=dev),
                                        thr=None, nobs=0)
            if st['thr'] is None or not has_prev:                    # curvature deciles of this basis
                lv = lam[live].float(); sub = lv[torch.randperm(lv.numel(), device=dev)[:200000]]
                st['thr'] = torch.quantile(sub, torch.linspace(0, 1, self.G + 1, device=dev)[1:-1])
            grp = torch.bucketize(lam.float(), st['thr']); grp = torch.where(live, grp, torch.full_like(grp, self.G))
            cnt = S(torch.ones_like(gf), grp).clamp_min(1)
            Cf = C.float(); sg = at(st['s'], grp, 1.0); on = self.t > self.start   # early training: no prediction, no trust
            if first:
                Cn = gf
            elif not has_prev:                                         # refresh step: C was transported; plain filter step, no statistics
                Cn = Cf + at(st['K'], grp, 1.0) * (gf - Cf)
            else:
                tp = max(t - 1, 1)
                Dp = torch.where(live, Cf / ((u.float() / (1 - self.b2 ** tp)).sqrt() + self.eps), torch.zeros_like(Cf)) * sg
                h = -st['lr_prev'] * lam * Dp; dg = gf - Cf
                ema(st['num'], S(dg * h, grp)); ema(st['den'], S(h * h, grp)); st['c'] = (st['num'] / st['den'].clamp_min(1e-30)).clamp_min(0)
                res = dg - at(st['c'], grp, 0.0) * h
                ema(st['r_res'], S(res * res, grp)); ema(st['r_dg'], S(dg * dg, grp)); st['r2'] = 1 - st['r_res'] / st['r_dg'].clamp_min(1e-30)
                ce = st['c'] * st['r2'].clamp(0, 1) * float(on); ph = at(ce, grp, 0.0) * h; gp = Cf + ph; e = gf - gp
                ema(st['V'], S(e * e, grp) / cnt); ema(st['F'], S((at(st['c'] * st['r2'].clamp(0, 1), grp, 0.0) * h) ** 2, grp) / cnt)
                if self.gdiff is not None:
                    d = L.to_basis(self.gdiff[l]); ema(st['R'], S(d * d, grp) / cnt)
                st['nobs'] += 1
                if self.gdiff is not None and st['nobs'] >= 5:
                    R = st['R'] / (1 - self.beta ** st['nobs']); V = st['V'] / (1 - self.beta ** st['nobs'])
                    Pp = torch.maximum(V - R, 1e-3 * R); K = (Pp / (Pp + R).clamp_min(1e-30)).clamp(KAL['kmin'], 1.0)
                    st['Q'] = (Pp - st['Ppost']).clamp_min(0); st['Ppost'] = (1 - K) * Pp; st['K'] = K
                    if self.trust > 0 and on:
                        Fb = st['F'] / (1 - self.beta ** st['nobs']); rho = st['Q'].sqrt() / Fb.sqrt().clamp_min(1e-30)
                        ok = Fb.sqrt() > 1e-3 * (S(gf * gf, grp) / cnt).sqrt()
                        fac = (self.trust / rho.clamp_min(1e-30)).clamp(0.95, 1.05)
                        st['s'] = torch.where(ok, st['s'] * fac, st['s']).clamp(0.25, 4.0); sg = at(st['s'], grp, 1.0)
                Cn = gp + at(st['K'], grp, 1.0) * e
            C.copy_(Cn.to(C.dtype))
            v = u.float().mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); u.copy_(v.to(u.dtype))
            D = Cn / ((v / (1 - self.b2 ** t)).sqrt() + self.eps) * sg
            st['lr_prev'] = lr_t.clone()
            return torch.where(live, D, torch.zeros_like(D))
        self._upd = upd

    def log_groups(self):
        """per curvature decile (1 flattest .. 10 stiffest): median over layers of c, R2, K, R, Q, rho, s."""
        keys = ['c', 'r2', 'K', 'R', 'Q', 's']; out = {}
        sts = [st for st in self._st if st is not None]
        if not sts: return out
        for k in keys: out[k] = [float(x) for x in torch.stack([st[k] for st in sts]).median(0).values]
        out['rho'] = [float(x) for x in torch.stack([st['Q'].sqrt() / (st['F'] / (1 - self.beta ** max(st['nobs'], 1))).sqrt().clamp_min(1e-30)
                                                       for st in sts]).median(0).values]
        return out

class KronQAdamU(KronQLM):
    """KronQLM with the learned multipliers on top of Adam's step (diagnosis only, the 2x2 cell 'm/sqrt(v), multipliers on'):
    D = exp(u) m_hat / (sqrt(v_hat) + eps) on live modes; u by KronQ's own hypergradient with this D as the previous push. v is kept
    per layer and moved between bases by squared overlaps at a refresh, as KronQAdam's v (the bases' transport calls are recorded)."""
    def __init__(self, *args, b2=0.95, eps=1e-8, **kw):
        super().__init__(*args, **kw); self.b2, self.eps = b2, eps
        self._v = [torch.zeros(L.u.shape, device=L.u.device) for L in self.layers]; self._V = [{} for _ in self.layers]
        self._tr = [(L.S.transport, L.A.transport) for L in self.layers]; self._k = 0; self._idx = {id(L): l for l, L in enumerate(self.layers)}
        for l, L in enumerate(self.layers):
            for side, B in (('S', L.S), ('A', L.A)):
                def rec(T, V, s, squared=False, _o=B.transport, _l=l, _side=side): self._V[_l][_side] = V; return _o(T, V, s, squared)
                B.transport = rec
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1; t = max(self.t, 1)
            if self._V[l]:                                       # refreshed this step: move v with the squared overlaps
                tS, tA = self._tr[l]; self._v[l] = tA(tS(self._v[l], self._V[l]['S'], 'L', True), self._V[l]['A'], 'R', True); self._V[l] = {}
            v = self._v[l]
            lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max()
            if has_prev:                                         # previous push D_{t-1} from C, v, u at t-1
                Dp = torch.exp(u.float()) * (C.float() / (1 - b1 ** (t - 1))) / ((v / (1 - self.b2 ** (t - 1))).sqrt() + self.eps)
                hg = -(lr_t * g) * torch.where(live, Dp, torch.zeros_like(g)); hg2 = hg * hg
            C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); gf = g.float(); v.mul_(self.b2).add_(gf * gf, alpha=1 - self.b2)
            if has_prev:
                r_.mul_(0.99).add_(hg2.mean(1), alpha=0.01); c_.mul_(0.99).add_(hg2.mean(0), alpha=0.01)
                den = (r_[:, None] * c_[None, :] / (r_.mean() + 1e-30)).sqrt()
                u.copy_((u.float() - beta_u * hg / (den + 1e-30)).clamp(-u_clamp, u_clamp).to(u.dtype))
            D = torch.exp(u.float()) * (C.float() / (1 - b1 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)
            return torch.where(live, D, torch.zeros_like(D))
        self._upd = upd

    def _push(self, L, g):
        t = max(self.t, 1); v = self._v[self._idx[id(L)]]
        if L.S.e is None or L.A.e is None: lam = torch.ones_like(g)
        else: lam = L.S.e[:, None] * L.A.e[None, :]
        D = torch.exp(L.u.float()) * (L.C.float() / (1 - 0.9 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)
        return torch.where(lam > self.h['reltol'] * float(lam.max()), D, torch.zeros_like(g))

    def step(self, lr=None):
        self._k = 0
        with swapped(kronq_lm, self._upd): super().step(lr)

class KronQLong(KronQLM):
    """KronQLM with a long-horizon hypergradient for the multipliers (TEST, 2026-10-16; --kq_step long --kq_hz H): u is driven by the
    current gradient against the EMA of the past steps (time constant H steps) instead of the previous step alone, so it rises only
    where steps keep paying off over many steps. The twin dumps showed the one-step agreement strongest on flat modes and gone after
    ~20 steps, while the multipliers grew 5-20x on those modes. One extra state tensor per weight (the step EMA), moved between bases
    with the bases (linear transport, as the momentum)."""
    def __init__(self, *args, hz=50.0, **kw):
        super().__init__(*args, **kw); self.bd = 1.0 - 1.0 / hz
        self._ds = [torch.zeros(L.u.shape, device=L.u.device) for L in self.layers]; self._V = [{} for _ in self.layers]
        self._tr = [(L.S.transport, L.A.transport) for L in self.layers]; self._k = 0
        for l, L in enumerate(self.layers):
            for side, B in (('S', L.S), ('A', L.A)):
                def rec(T, V, s_, squared=False, _o=B.transport, _l=l, _side=side): self._V[_l][_side] = V; return _o(T, V, s_, squared)
                B.transport = rec
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1
            if self._V[l]:
                tS, tA = self._tr[l]; self._ds[l] = tA(tS(self._ds[l], self._V[l]['S'], 'L'), self._V[l]['A'], 'R'); self._V[l] = {}
            ds = self._ds[l]
            lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max()
            if has_prev:
                hg = -(lr_t * g) * torch.where(live, ds, torch.zeros_like(g)); hg2 = hg * hg
            C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); Cf = C.float()
            if has_prev:
                r_.mul_(0.99).add_(hg2.mean(1), alpha=0.01); c_.mul_(0.99).add_(hg2.mean(0), alpha=0.01)
                den = (r_[:, None] * c_[None, :] / (r_.mean() + 1e-30)).sqrt()
                u.copy_((u.float() - beta_u * hg / (den + 1e-30)).clamp(-u_clamp, u_clamp).to(u.dtype))
            D = torch.where(live, torch.exp(u.float()) * torch.sign(Cf), torch.zeros_like(Cf))
            ds.mul_(self.bd).add_(D, alpha=1 - self.bd)
            return D
        self._upd = upd

    def step(self, lr=None):
        self._k = 0
        with swapped(kronq_lm, self._upd): super().step(lr)


class KronQPM(KronQLM):
    """Per-mode KronQ (TEST, 2026-10-16; --kq_step pm). No learned multipliers. Modes split once per basis refresh by KronQ's curvature
    lam_ij = s_i a_j; only its ranking and ratios are used, never its absolute scale (2026-10-16: the per-mode cap at the Newton
    distance, which needed a fitted scale factor, was dropped; it never bound, and m_hat / sqrt(v_hat) already shrinks near a minimum):
      stiff (top --pm_stiff of the layer's live modes; stable directions, persistent gradient): Adam's step with a long horizon,
        m_hat / sqrt(v_hat) (b1 --pm_b1, b2 --pm_b2);
      bulk (the rest; eigenvectors not individually defined, nothing persists over 500 steps), by --pm_bulk:
        sign      sign of the momentum (b1 0.9), u = 0;
        gn        stateless damped Gauss-Newton allocation g / (lam + rho), rho = median bulk lam, from this step's gradient;
        gn_noise  gn times the within-step noise shrinkage max(0, 1 - ((h1 - h2) / (h1 + h2))^2) of the two half-batch gradients;
        the gn steps are rescaled per layer to the sign step's RMS (1 per bulk mode), so only the allocation changes.
    Stiff state (two tensors per weight) moved between bases with the bases (m linear, v by squared overlaps)."""
    def __init__(self, *args, bulk='sign', stiff=0.1, b1s=0.99, b2s=0.99, **kw):
        super().__init__(*args, **kw); self.bulk, self.stiff, self.b1s, self.b2s = bulk, stiff, b1s, b2s
        self._m = [torch.zeros(L.u.shape, device=L.u.device) for L in self.layers]; self._v = [torch.zeros(L.u.shape, device=L.u.device) for L in self.layers]
        self._mask = [None] * len(self.layers); self._V = [{} for _ in self.layers]; self._k = 0; self.half = None; self.ts = [0] * len(self.layers)
        self._tr = [(L.S.transport, L.A.transport) for L in self.layers]
        for l, L in enumerate(self.layers):
            for side, B in (('S', L.S), ('A', L.A)):
                def rec(T, V, s_, squared=False, _o=B.transport, _l=l, _side=side): self._V[_l][_side] = V; return _o(T, V, s_, squared)
                B.transport = rec
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1; L = self.layers[l]; gf = g.float()
            if self._V[l]:
                tS, tA = self._tr[l]; VS, VA = self._V[l]['S'], self._V[l]['A']
                self._m[l] = tA(tS(self._m[l], VS, 'L'), VA, 'R'); self._v[l] = tA(tS(self._v[l], VS, 'L', True), VA, 'R', True).clamp_min(0); self._V[l] = {}
            if self._mask[l] is None or not has_prev:           # groups and calibrated curvature: once per basis
                lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max(); lt = lam
                thr = torch.quantile(lam[live].float()[torch.randperm(int(live.sum()), device=lam.device)[:200000]], 1 - self.stiff)
                st = live & (lam >= thr); bk = live & ~st
                self._mask[l] = (st, bk, lt.clamp_min(1e-30), float(lt[bk].median()) if bk.any() else 1.0)
            st, bk, lt, rho = self._mask[l]
            C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); Cf = C.float()
            self.ts[l] += 1; t = self.ts[l]; m, v = self._m[l], self._v[l]
            m.mul_(self.b1s).add_(gf, alpha=1 - self.b1s); v.mul_(self.b2s).add_(gf * gf, alpha=1 - self.b2s)
            mh = m / (1 - self.b1s ** t); vh = v / (1 - self.b2s ** t)
            Ds = mh / (vh.sqrt() + 1e-30)
            if self.bulk == 'sign': Db = torch.sign(Cf)
            else:
                a = gf / (lt + rho)
                if self.bulk == 'gn_noise' and self.half is not None:
                    with kronq_lm._fp32(): h1 = 2 * L.to_basis(self.half[l]).float()
                    h2 = 2 * gf - h1; sh = (1 - ((h1 - h2) / (h1 + h2 + 1e-30)) ** 2).clamp_min(0); a = a * sh
                nb = bk.sum().clamp_min(1); Db = a * (nb.float().sqrt() / (a[bk].norm() + 1e-30))
            return torch.where(st, Ds, torch.where(bk, Db, torch.zeros_like(Db)))
        self._upd = upd

    def step(self, lr=None):
        self._k = 0
        with swapped(kronq_lm, self._upd): super().step(lr)


class MultLog:
    """What do KronQ's learned multipliers reward? (diagnosis only, 2026-10-16; --kq_log_mult N). Wraps the per-layer update and, at
    steps 50, 100, 200 and every N, takes a snapshot of up to --kq_log_modes sampled live modes per layer: u, e^u, the signal-to-noise
    m_hat^2 / v_hat (v an EMA of the squared basis gradient, beta 0.95, kept only for this log), the curvature rank of the mode in its
    layer (0 lowest .. 1 highest) and the sign of the step. h = 1, 10, 50 steps later it records the agreement -sign(g_{t+h}) sign(D_t)
    (+1: the step direction still lowers the loss h steps on; 0 on average: no lasting payoff). h = 1 is what the hypergradient sees.
    The later gradient is taken in the basis of the snapshot (the bases are kept), so a refresh in between does not drop it. Emitted as 'mult_log' per snapshot step: pooled
    over layers, by decile of u and by decile of signal-to-noise, plus correlations."""
    H = (1, 10, 50)

    def __init__(self, opt, every, nmodes):
        self.opt, self.every, self.nmodes = opt, every, nmodes; self.k = 0; self.v = [None] * len(opt.layers); self.snaps = []
        self.orig = kronq_lm._update_c

    def upd(self, g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
        l = self.k; self.k += 1; t = self.opt.t; gf = g.float()
        self.v[l] = gf * gf if self.v[l] is None else self.v[l].mul_(0.95).add_(gf * gf, alpha=0.05)
        for sn in self.snaps:
            d = sn['L'].get(l); h = t - sn['t']
            if d is None or h not in self.H: continue
            L = self.opt.layers[l]
            if all(x is y for x, y in zip((L.S.U, L.S.Ur, L.A.U, L.A.Ur), d['basis'])): go = gf
            else:                                                # the gradient in the snapshot's basis
                cur = (L.S.U, L.S.Ur, L.A.U, L.A.Ur); L.S.U, L.S.Ur, L.A.U, L.A.Ur = d['basis']
                with kronq_lm._fp32(): go = L.to_basis(L.grad()).float()
                L.S.U, L.S.Ur, L.A.U, L.A.Ur = cur
            d['a'][h] = (-torch.sign(go.flatten()[d['idx']]) * d['sgn']).cpu()
        D = self.orig(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol)
        if t in (50, 100, 200) or t % self.every == 0:
            if not self.snaps or self.snaps[-1]['t'] != t: self.snaps.append(dict(t=t, L={}))
            lam = (Se[:, None] * Ae[None, :] * lam_scale).flatten(); live = (lam > reltol * lam.max()).nonzero().flatten()
            idx = live[torch.randperm(len(live), device=live.device)[: self.nmodes]]
            rank = torch.empty_like(lam); rank[torch.argsort(lam)] = torch.arange(len(lam), device=lam.device, dtype=lam.dtype) / max(1, len(lam) - 1)
            uu = u.float().flatten()[idx]; Cf = C.float().flatten()[idx] / (1 - b1 ** t); vf = self.v[l].flatten()[idx] / (1 - 0.95 ** t)
            self.snaps[-1]['L'][l] = dict(idx=idx, u=uu.cpu(), snr=(Cf * Cf / (vf + 1e-30)).cpu(), rank=rank[idx].cpu(), sgn=torch.sign(Cf), a={},
                                         basis=(self.opt.layers[l].S.U, self.opt.layers[l].S.Ur, self.opt.layers[l].A.U, self.opt.layers[l].A.Ur))
        return D

    def step(self, lr):
        self.k = 0
        with swapped(kronq_lm, self.upd): self.opt.step(lr)

    def flush(self, final=False):
        """emit and drop the snapshots that are complete (t + 50 passed), or all at the end."""
        keep = []
        for sn in self.snaps:
            if not final and self.opt.t < sn['t'] + max(self.H): keep.append(sn); continue
            Ls = list(sn['L'].values())
            if not Ls: continue
            cat = lambda k: torch.cat([d[k] for d in Ls]); u, snr, rank = cat('u'), cat('snr'), cat('rank')
            ag = {h: torch.cat([d['a'][h] if h in d['a'] else torch.full_like(d['u'], float('nan')) for d in Ls]) for h in self.H}
            def bins(key):
                o = torch.argsort(key); out = []
                for g in torch.tensor_split(o, 10):
                    row = dict(u=float(u[g].mean()), eu=float(u[g].exp().mean()), snr=float(snr[g].mean()), rank=float(rank[g].mean()))
                    for h in self.H:
                        x = ag[h][g]; x = x[~torch.isnan(x)]; row[f'a{h}'] = float(x.mean()) if len(x) else None; row[f'n{h}'] = len(x)
                    out.append(row)
                return out
            def corr(x, y):
                m = ~(torch.isnan(x) | torch.isnan(y)); x, y = x[m] - x[m].mean(), y[m] - y[m].mean()
                return float((x * y).sum() / ((x * x).sum().sqrt() * (y * y).sum().sqrt() + 1e-30)) if m.sum() > 10 else None
            eu = u.exp(); ls = (snr + 1e-12).log()
            emit('mult_log', dict(by_u=bins(u), by_snr=bins(snr), corr_u_logsnr=corr(u, ls), corr_u_rank=corr(u, rank),
                                  **{f'corr_u_a{h}': corr(u, ag[h]) for h in self.H}, corr_a1_a50=corr(ag[1], ag[50]),
                                  step_mass_low_snr=float(eu[snr < 0.1].sum() / eu.sum()), frac_low_snr=float((snr < 0.1).float().mean()),
                                  n=len(u)), sn['t'])
        self.snaps = keep


p = argparse.ArgumentParser()
p.add_argument('--opt', choices=['kronq', 'adamw', 'soap', 'muon'], required=True)
p.add_argument('--embed', type=int, default=0); p.add_argument('--depth', type=int, default=0)
p.add_argument('--flops', type=float, default=0.0); p.add_argument('--budget', type=float, default=0.0)
p.add_argument('--patch', type=int, default=8); p.add_argument('--window', type=int, default=8); p.add_argument('--head_dim', type=int, default=32)
p.add_argument('--h5', default=os.path.expandvars('$SCRATCH/training_data/2d_turbulence/full_index.h5'))
p.add_argument('--train0', type=int, default=20000); p.add_argument('--train1', type=int, default=420000); p.add_argument('--test0', type=int, default=420000)
p.add_argument('--lead', type=int, default=10); p.add_argument('--buffer', type=int, default=16)
p.add_argument('--batch', type=int, default=64); p.add_argument('--steps', type=int, default=2000); p.add_argument('--eval_every', type=int, default=200)
p.add_argument('--nval', type=int, default=512); p.add_argument('--rollout', type=int, default=50); p.add_argument('--rollout_starts', type=int, default=256, help='rollout starts (default 256 since 2026-10-19: 16 did not resolve 10 % differences between finished arms at 10-20 steps, ROLLOUT_QUALITY.md 7)')
p.add_argument('--save_final', type=int, default=1, help='save the final weights (and the optimizer state when it has a state_dict) to --state_dir, or to <out>_final.pt, so that the fast residual energy (ROLLOUT_QUALITY.md) can be measured on finished runs')
p.add_argument('--lr', type=float, default=1e-4); p.add_argument('--lr_adam', type=float, default=5e-4); p.add_argument('--warmup', type=int, default=0)
p.add_argument('--wd_abs', type=float, default=0.0, help='decay per step at peak lr')
p.add_argument('--twin', type=int, default=0, help='TEST: carry a shadow of the other optimizer (soap for kronq, kronq for soap) on this trajectory')
p.add_argument('--twin_lr', type=float, default=0.0); p.add_argument('--twin_dir', default='')
p.add_argument('--dump_dir', default='', help='ANALYSIS (--opt soap, plain path): at steps 1-100, every 10 to 1000, every --dump_late after, save weights W, the clipped batch gradient G, '
               'a half-batch gradient H1 (first half of the batch, same clip factor; per-mode noise of G = (H1 - G)^2), the clip factor and the full optimizer state (bases, v, gains) to DIR/step_N.pt. '
               'The extra half-batch backward uses torch.autograd.grad (does not touch .grad; no dropout in the model), so the trajectory is unchanged')
p.add_argument('--dump_late', type=int, default=100)
p.add_argument('--dump_dense', type=int, default=0, help='ANALYSIS: also dump at every one of the first N steps after the start (useful after --resume)')
p.add_argument('--dump_gn', type=int, default=0, help='ANALYSIS: at the first dump, also save the Kronecker-factored Gauss-Newton eigenbases of every block Linear: input factor A = E[x x^T] '
               'and output factor S = E[d d^T] from one probe backward on the half batch with standard-normal output cotangents (own RNG; trajectory unchanged)')
p.add_argument('--twin_soap', type=int, default=0, help='ANALYSIS (--opt soap --soap_kal ..., with --dump_dir): plain SOAP as a shadow on this trajectory. Each step the shadow updates from the same weights and '
               'clipped gradient first (betas --twin_b1, 0.95; lr --twin_lr x schedule), its update dS is recorded and the weights restored; then the primary steps as usual. Same gradients, so '
               'the shadow basis and v equal the primary (checked); only the momentum differs. Per step: |dK|, |dS|, cos per tensor (twin_cos.npy); dumps add dK, dS and the shadow momentum')
p.add_argument('--twin_b1', type=float, default=0.98)
p.add_argument('--soap_shampoo_beta', type=float, default=-1.0, help='TEST: EMA of SOAP factor statistics G G^T / G^T G that set the eigenbasis (-1 = SOAP default, = beta2 0.95)')
p.add_argument('--dec_plain', type=float, default=0.0, help='TEST: decoupled decay per step at peak lr on KronQ weights except q, k (follows the lr schedule)')
p.add_argument('--dec_sel', type=float, default=0.0, help='TEST: curvature-selective decay per step at peak lr, mode rate dec_sel / (1 + lam / lam_med), q, k excluded')
p.add_argument('--dec_every', type=int, default=10)
p.add_argument('--kq_probe', default='fisher', choices=['fisher', 'emp']); p.add_argument('--reg_r', type=float, default=0.0); p.add_argument('--reg_p', type=float, default=1.0)
p.add_argument('--pm_bulk', default='sign', choices=['sign', 'gn', 'gn_noise']); p.add_argument('--pm_stiff', type=float, default=0.1)
p.add_argument('--pm_b1', type=float, default=0.99); p.add_argument('--pm_b2', type=float, default=0.99)
p.add_argument('--kq_null', type=int, default=0, help='TEST: remove the per-head QK-norm null directions (the head rows of [W|b] of q and k) from each step')
p.add_argument('--kq_hz', type=float, default=50.0, help='kq_step long: time constant of the step EMA')
p.add_argument('--kq_log_mult', type=int, default=0); p.add_argument('--kq_log_modes', type=int, default=4096)
p.add_argument('--kq_kalman', default='', choices=['', 'adapt', 'fixed', 'order2']); p.add_argument('--kal_trust', type=float, default=0.0); p.add_argument('--kal_beta', type=float, default=0.9); p.add_argument('--kal_start', type=int, default=500)
p.add_argument('--decay_shape', default='linear', choices=['linear', 'sqrt', 'cos'], help='--decay_start cooldown shape: linear, 1 - sqrt (fast first drop, long tail at small lr), or cosine')
p.add_argument('--decay_start', type=int, default=0, help='--sched wsd: explicit decay start step (0 = from --decay_frac); -1 = never (stable only)'); p.add_argument('--decay_len', type=int, default=0, help='--sched wsd with --decay_start: decay length in steps')
p.add_argument('--save_state', default='', help='comma list of steps at which to save the FULL training state (weights, optimizer state, step, rng, data position) to --state_dir'); p.add_argument('--state_dir', default='')
p.add_argument('--resume', default='', help='full-state file from --save_state: continue from that step exactly (same data stream; schedule from --sched / --decay_start / --decay_len)')
p.add_argument('--osc_dir', default='', help='ANALYSIS (osc_probe.py): with --resume, measure the oscillation per mode over the run (fixed probe batch: 128 random training pairs, rng 4242, the same for every run) and save osc.pt there'); p.add_argument('--poly', type=int, default=0, help='TEST (poly_step.py; STABLE_PER_MODE_OPTIMIZER.md 10.2): with --opt soap, replace the SOAP step by the polynomial Gauss-Newton step of this degree (SOAP state is loaded and kept frozen, only as the analysis basis)'); p.add_argument('--poly_cb', type=int, default=32); p.add_argument('--poly_power', type=int, default=3); p.add_argument('--poly_margin', type=float, default=1.5); p.add_argument('--poly_delta', type=float, default=0.01); p.add_argument('--poly_c', type=float, default=0.5); p.add_argument('--poly_rho', type=float, default=0.1); p.add_argument('--poly_box', type=int, default=0, help='--poly: equal-size Taylor-radius step (poly_step._box_step): every mode moves delta unless it can be cleared in less; delta from the stage-error budget'); p.add_argument('--poly_expand', type=int, default=0, help='--poly: choose the step from the curvature-expanded model f + J d + 1/2 f[d,d] over span{poly step, -g, H g, previous step} (poly_step.py)'); p.add_argument('--poly_ekf', type=float, default=0.0, help='--poly: Kalman filter on the parameters (poly_step.py, note section 13) with fading-memory horizon H steps (0 = off)'); p.add_argument('--poly_kappa', type=float, default=6.3e-6, help='--poly_ekf: per-sample gradient-noise variance / curvature (measured, note 10.7b)'); p.add_argument('--poly_dprobes', type=int, default=8); p.add_argument('--poly_gb', type=int, default=0, help='--poly: gradient batch size (a multiple of --batch; 0 = --batch): further batches drawn from the stream for the gradient only')
p.add_argument('--edge_cap', type=float, default=0.0, help='TEST (edge_cap.py; KALMAN_PLAN.md 4b): margin M > 0 caps every momentum gain at 4 / (M a_top + 2), a_top tracked by a warm-started power iteration on the step operator every --edge_R steps'); p.add_argument('--edge_R', type=int, default=50)
p.add_argument('--lift_every', type=int, default=0, help='TEST (lift_kick.py; KALMAN_PLAN.md 4e): every N steps a kick along the preconditioned steepest ascent of the kernel along the residual, P B_r g, sized --lift_eta x the whitened length of the optimizer step (0 = off)'); p.add_argument('--lift_eta', type=float, default=0.3); p.add_argument('--lift_filt', type=int, default=1, help='--lift_every: residual filtered continuously, r - K r / lambda_top'); p.add_argument('--lift_cb', type=int, default=32)
p.add_argument('--fgamma_every', type=int, default=0, help='TEST (fgamma_drive.py; RKHS_FIBER.md 10.2): every N steps compute grad F_gamma (held rough error: error part + lift part) on a fresh probe batch, fold it into an EMA m, and drive the optimizer with (1 - mu) g + mu (|g|/|m|) m; 0 = off')
p.add_argument('--fgamma_mu', type=float, default=1.0, help='--fgamma_every: mixing weight mu of the EMA drive against the clipped loss gradient (0 = the unchanged optimizer)')
p.add_argument('--fgamma_beta', type=float, default=0.9, help='--fgamma_every: EMA factor of grad F_gamma across refreshes (memory 1/(1-beta) refreshes)')
p.add_argument('--fgamma_gamma', type=float, default=1e-3, help='--fgamma_every: gamma as a fraction of the top Ritz value of K on the probe batch')
p.add_argument('--fgamma_nb', type=int, default=16, help='--fgamma_every: probe batch size (pairs) per refresh'); p.add_argument('--fgamma_ms', type=int, default=32, help='--fgamma_every: Lanczos steps on K per refresh')
p.add_argument('--fgamma_start', type=int, default=0, help='--fgamma_every: first step at which the drive acts (0 = from the first step of this run)')
p.add_argument('--fgamma_mode', default='step', choices=['step', 'mix'], help="--fgamma_every: 'step' = a plain step -mu L m_hat after the optimizer step (L = its length); 'mix' = fold m into p.grad (diverges under SOAP's normalisation; record only)")
p.add_argument('--fgamma_t', type=float, default=0.02, help='--fgamma_every: displacement along -m_hat per refresh interval (parameter-norm units; the directional check reports the radius), applied in equal per-step pieces times --fgamma_mu')
p.add_argument('--fgamma_part', default='full', choices=['full', 'lift', 'err'], help="--fgamma_every: drive with grad F_gamma ('full'), its lift part alone ('lift'; the population-level component, RKHS_FIBER 10.3) or its error part alone ('err')")
p.add_argument('--fgamma_score_every', type=int, default=0, help='--fgamma_every: every N steps score F_gamma / slow share / leverage on a fixed probe set of --fgamma_score_nb pairs (also with --fgamma_mu 0)'); p.add_argument('--fgamma_score_nb', type=int, default=64)
p.add_argument('--fgamma_apply', default='pieces', choices=['pieces', 'once'], help="--fgamma_every: 'pieces' = the displacement spread over the interval's steps; 'once' = one nudge of --fgamma_t at each refresh")
p.add_argument('--fgamma_filt', type=int, default=0, help='--fgamma_every: remove the fast part (modes above gamma) of the drive output change by a least-norm Krylov correction per refresh')
p.add_argument('--fgamma_check', type=int, default=0, help='--fgamma_every: per refresh, F_gamma at theta - t m_hat against its first-order prediction (one extra Lanczos)')
p.add_argument('--edge_cap_w', type=int, default=0, help='TEST (fork 2026-10-19, with --edge_cap): the cap applied in proportion to each mode\'s share of the top direction (edge_cap.py weighted=True) instead of to every gain')
p.add_argument('--dump_kv', default='', help='ANALYSIS (fork 2026-10-19): comma-separated steps at which the per-mode gains Kv, SOAP v and the eigenvalue estimates diag(Q^T GG Q) of every tensor are saved to --dump_kv_dir (low-rank check of log Kv)'); p.add_argument('--dump_kv_dir', default='')
p.add_argument('--refresh_eps', type=float, default=0.0, help='TEST (fork 2026-10-19, --opt soap --soap_kal): refresh a tensor\'s eigenbasis when the off-diagonal energy share of Q^T GG Q (estimated each step from --refresh_cols sampled columns per side) has grown by more than this since its last refresh, instead of every 10 steps; at most every --refresh_max steps apart'); p.add_argument('--refresh_max', type=int, default=200); p.add_argument('--refresh_cols', type=int, default=16)
p.add_argument('--polys', default='', help='TEST (polys_opt.py; STABLE_PER_MODE_OPTIMIZER.md 17.15): exact top modes (this stored basis file) + nonnegative polynomial in the SOAP-basis-preconditioned deflated kernel; SOAP state only supplies the basis'); p.add_argument('--polys_d', type=int, default=8); p.add_argument('--polys_mu', type=float, default=16.0); p.add_argument('--polys_c', type=float, default=0.5); p.add_argument('--polys_cb', type=int, default=32); p.add_argument('--polys_R', type=int, default=100); p.add_argument('--polys_npr', type=int, default=64); p.add_argument('--polys_floor', type=float, default=1e-4); p.add_argument('--polys_thmin', type=float, default=1.0); p.add_argument('--polys_margin', type=float, default=1.5); p.add_argument('--polys_lamdecay', type=float, default=0.98); p.add_argument('--polys_eta', type=float, default=0.0); p.add_argument('--polys_beta', type=float, default=0.0); p.add_argument('--polys_wd', type=float, default=0.0)
p.add_argument('--hyb_basis', default='', help='TEST (hybrid_top.py; STABLE_PER_MODE_OPTIMIZER.md 17 M1b): with --opt soap, the stored top Ritz vectors (basis_repro.py) are stepped exactly at a = --hyb_c; SOAP keeps the rest'); p.add_argument('--hyb_thmin', type=float, default=1.0); p.add_argument('--hyb_c', type=float, default=0.5); p.add_argument('--hyb_refresh', type=int, default=0, help='--hyb_basis: every N steps, Rayleigh-Ritz of the top block at the current weights (k curvature products): exact curvatures and residuals; the bulk step\'s push on the top is cancelled every step from the residuals'); p.add_argument('--hyb_aware', type=int, default=0, help='--hyb_basis: step-aware top step (one curvature product per step: the bulk step\'s effect on the top modes, U^T G bulk, is included in their target)'); p.add_argument('--hyb_deflate', type=int, default=0, help='--hyb_basis: SOAP is given the gradient with the top projected out (its basis and moments describe the bulk)')
p.add_argument('--hyb_mult', type=float, default=1.0, help='--hyb_basis: the bulk step multiplied by this factor (the bulk lr raised, SOAP state untouched; LIFT_STEP.md 9)'); p.add_argument('--hyb_rho', type=float, default=0.0, help='--hyb_basis: stage-error guard, the bulk multiplier halved while the step\'s relative Taylor remainder on HYB_GCB pairs exceeds this (0 = off)')
p.add_argument('--resp_dir', default='', help='ANALYSIS (osc_probe.RespProbe; STABLE_PER_MODE_OPTIMIZER.md 17.7 M1): with --resume, per-mode response of the run own steps (block 1, SOAP basis fixed at the start): raw gradient, same-batch gradient after the step and weight change, for --resp_nm sampled modes'); p.add_argument('--resp_nm', type=int, default=16384)
p.add_argument('--ring_dir', default='', help="ANALYSIS (osc_probe.RingProbe): with --resume, the facts note's F12 ring test inside the harness (block 1, SOAP basis fixed at the start, 50-step settle, ACF to lag 400)"); p.add_argument('--osc_top', type=int, default=64); p.add_argument('--osc_lanczos', type=int, default=120); p.add_argument('--osc_nz', type=int, default=32)
p.add_argument('--sched', default='linear', choices=['linear', 'cosine', 'wsd'], help='after warmup: linear decay to 0 (the original), cosine to --lr_min, or warmup-stable-decay (constant, then linear to --lr_min over the last --decay_frac of the run)')
p.add_argument('--decay_frac', type=float, default=0.2); p.add_argument('--lr_min', type=float, default=0.0, help='final lr as a fraction of the peak (cosine, wsd)')
p.add_argument('--kal_pair', type=int, default=0, help='TEST: the filter observes non-overlapping pair averages (g_t + g_t-1) / 2 and updates every second step (slow part: the edge-of-stability component that flips sign each step cancels, and the pairs carry independent noise); v still from every g_t; one bf16 tensor per weight; pairs restart at basis refreshes')
p.add_argument('--kal_transport', type=int, default=0, help='TEST: after each step past --kal_start, add (1 - prod(1 - K)) x the exact change of the gradient on the same batch (g(W_new) - g(W_old)) to the Kalman momentum: one extra forward / backward per step')
p.add_argument('--kq_swap', type=int, default=0, help='TEST: KronQ basis from SOAP statistics (EMA factors of G G^T and G^T G of the batch gradient), no capture; all modes live'); p.add_argument('--kal_k', type=float, default=1 / 6)
p.add_argument('--kal_k0', type=float, default=1.0); p.add_argument('--kal_eta', type=float, default=0.05); p.add_argument('--kal_kmin', type=float, default=0.02)
p.add_argument('--kq_step', default='sign', choices=['sign', 'adam', 'adamu', 'long', 'pm', 'reg']); p.add_argument('--adam_b2', type=float, default=0.95); p.add_argument('--kq_ceil_late', type=float, default=0.0); p.add_argument('--lr_pow', type=float, default=1.0); p.add_argument('--kq_ushrink', type=float, default=0.0); p.add_argument('--kq_ureset', type=int, default=0)
p.add_argument('--ckpt_dir', default=''); p.add_argument('--ckpt_at', default='0.1,0.2,0.3'); p.add_argument('--rewind', default='')
p.add_argument('--decay', choices=['tied', 'cut', 'constcut'], default='tied'); p.add_argument('--decay_cut', type=float, default=0.6667)
p.add_argument('--grad_clip', type=float, default=1.0, help='baselines only (the source clips at 1)')
p.add_argument('--ema_half', default='', help='ANALYSIS: comma list of half-lives (steps) of weight EMAs, started at the first step of this run; each is evaluated at every eval as val_ema<H>')
p.add_argument('--soap_b1', type=float, default=0.95, help='SOAP: first-moment beta (TEST ablation; source 0.95)'); p.add_argument('--kal_floor_lr', type=float, default=0.0, help='TEST (--soap_kal adapt): gain floor follows the lr schedule, floor_t = --kal_kmin x (lr_t / lr_peak)^(-p): p = 1 shortens the averaging horizon in proportion to the lr (horizon ~ lr), p < 0 lengthens it as the lr falls')
p.add_argument('--kal_hold_decay', type=int, default=0, help='TEST (--soap_kal adapt, --sched wsd): from the decay start on, the gain is held at --kal_kmin instead of adapting (the rule otherwise releases it late in the decay)')
p.add_argument('--kal_ramp', type=int, default=0, help='TEST (--soap_kal fixed): the gain follows a fixed log-linear schedule from 1 - --kal_b_start to 1 - --kal_b_end over this many steps (a beta1 warm-up, as AdEMAMix warms its slow beta), then stays'); p.add_argument('--kal_b_start', type=float, default=0.9); p.add_argument('--kal_b_end', type=float, default=0.995)
p.add_argument('--soap_kal', default='', choices=['', 'adapt', 'fixed'], help='TEST: SOAP with only its first moment replaced by the Kalman momentum (gain flags --kal_*)'); p.add_argument('--soap_kal_permode', type=int, default=0, help='TEST: 1 = per-mode gain K_k = K_tensor exp(delta_k), delta <- clamp(delta + eta (rho - mean rho), -4, 4), rho = e_t e_t-1 / (e_t^2 + e_t-1^2); 2 = model-based per-mode gain (split-half noise, covariance-matched drift, optimal gain, shrunk toward the tensor gain by its own reliability; KALMAN_PLAN.md section 4); 2-D tensors'); p.add_argument('--kal_pm_eta', type=float, default=0.01); p.add_argument('--pm_h', type=float, default=100.0, help='--soap_kal_permode 3: horizon of the factored statistics (pooled over a matrix side: 100 x min(o, n) samples per row / column)'); p.add_argument('--pm_force_s0', type=int, default=0, help='--soap_kal_permode 2 check: shrinkage forced to 0 (every mode at the tensor gain; must reproduce --soap_kal adapt)'); p.add_argument('--soap_block', type=int, default=0, help='SOAP TEST: block-diagonal statistics of this size (0 = full)')
p.add_argument('--kal_stiff', type=float, default=None, help='TEST (--soap_kal adapt): per-mode gain on 2-D tensors scaled by stiffness, K_i = K_T (v_i / v_ref) ** p, v = SOAP second moment, v_ref = geometric mean over live modes, clamped to [--kal_stiff_kmin, 1]; p = this flag. Off when unset; 0 runs the code path and reproduces the per-tensor gain (feature-off check)')
p.add_argument('--soap_v_gain', default='', choices=['', 'adapt'], help='TEST (--opt soap, tensors of dim <= 2): the second-moment EMA gain K_v (SOAP: 1 - beta2 fixed) adapted per tensor by whitening, like the momentum gain: u = (g~^2 - v_hat) / ref (ref = slow EMA of g~^2, --vg_ref), a, b = 0.9-smoothed sums of u_t u_t-1 and u_t^2, K_v <- clip(K_v exp(--vg_eta a / b), --vg_kmin, 1); starts at 1 - beta2; bias correction 1 - prod(1 - K_v). Synthetic check (scratch svf4.py): matches the best fixed beta2 at every drift rate tested')
p.add_argument('--vg_eta', type=float, default=0.05); p.add_argument('--vg_kmin', type=float, default=1e-3); p.add_argument('--vg_ref', type=float, default=0.999)
p.add_argument('--soap_v', default='adam', choices=['adam', 'adafactor', 'kron'], help='TEST (--opt soap, 2-D tensors preconditioned on both sides): the second moment in the denominator. adam = SOAP default (per-coordinate EMA of g~^2); adafactor = rank-1 (row / column EMAs of g~^2, v_ab = r_a c_b / sum r; SOAP paper sec. 7.2.1); kron = from SOAP own factor statistics, v_ab = diag(Q_L^T L Q_L)_a diag(Q_R^T R Q_R)_b / tr L (Shampoo / K-FAC eigenvalues), current g~ included')
p.add_argument('--kal_smooth', type=float, default=0.9, help='TEST (--soap_kal adapt): smoothing of the per-tensor sums of e_t e_t-1 and e_t^2 that drive the gain (0.9 = the inherited value)')
p.add_argument('--pm4_beta', type=float, default=0.9, help='TEST (--soap_kal_permode 4): smoothing of the per-mode sums of e_t e_t-1 and e_t^2 (0.9 = the per-tensor rule)')
p.add_argument('--pm4_split', type=int, default=0, help='TEST (--soap_kal_permode 4): reproducibility of the per-mode signal: at each evaluation, the across-mode correlation of the per-mode lag statistic rho = av / bv with its value at the previous evaluation (windows far apart in time; set --pm4_beta so the EMA window is much shorter than --eval_every). An even / odd split is not used: neighbouring products share an innovation and give a negative correlation on pure noise (checked)')
p.add_argument('--pm4_pool', type=int, default=0, help='CHECK (--soap_kal_permode 4): every mode is fed the tensor sums ac / bc instead of its own; must reproduce --soap_kal adapt bit for bit (tests the per-mode state, ordering and application with a non-trivial gain path)')
p.add_argument('--pm4_rel', type=int, default=0, help='TEST (--soap_kal_permode 4): diagnostic; per-mode gains rescaled to the tensor level, K_i = K_T exp(log Kv_i - mean log Kv), clamped to [--pm4_rel_kmin, 1]: keeps the per-mode assignment, removes the change of overall level')
p.add_argument('--pm4_rel_kmin', type=float, default=0.001)
p.add_argument('--pm4_transport', type=int, default=0, help='TEST (--soap_kal_permode 4): at each basis refresh, carry the per-mode sums av / bv and log Kv into the new eigenbasis by the squared overlaps W = (Q_old^T Q_new)^2 on each side (each new mode a weighted mean of the old modes it overlaps), instead of keeping them by sort position as SOAP keeps v')
p.add_argument('--pm4_frame', type=int, default=0, help='TEST (--soap_kal_permode 4, not with --pm4_transport): per-mode statistics and gains live in a separate STABLE frame Q_s, set to SOAP basis every '
               'this many steps (stats carried to the new frame by column-normalised squared overlaps, float64) and fixed in between. The momentum update is the per-tensor one plus a correction '
               'A^T [(K_mode - K_T) * (A e B)] B^T with A = Q_sL^T Q_L, B = Q_R^T Q_sR, which is exactly 0 when every mode is at the tensor gain (pooled check is bitwise)')
p.add_argument('--kfd_rank', type=int, default=0, help='TEST (--soap_kal adapt, 2-D tensors preconditioned on both sides): per matrix, track the r directions of largest step-to-step gradient '
               'fluctuation online (Oja on d_t = G_t - G_t-1, weight space, rate --kfd_beta) and give the innovation component along them its own gains K_U (one per direction, whitening rule). '
               'Update = per-tensor update + U [(K_U - K_T) * U^T E] mapped to SOAP basis; exactly 0 when K_U = K_T (--kfd_pool 1 check is bitwise)')
p.add_argument('--kfd_beta', type=float, default=0.99); p.add_argument('--kfd_pool', type=int, default=0)
p.add_argument('--pm5', type=int, default=0, help='TEST (--soap_kal adapt; 2-D tensors preconditioned on both sides): FACTORED per-mode gain K_ab = exp(alpha_a + beta_b) (o + n numbers per matrix) '
               'in a stable frame reset to SOAP basis every --pm5_frame steps (alpha, beta, statistics carried by column-normalised squared overlaps). 1 = row / column lag-1 whitening '
               '(the tensor rule pooled per row and per column, each at rate eta/2); 2 = direct drift-to-noise: half-batch noise r per step and covariance matching q = K(2-K) E[e^2] - 2 K r, '
               'pooled per row / column (EMA --pm5_beta), log K_ab = log K*_row + log K*_col - log K*_all (split backward). Applied as a correction to the per-tensor update; --pm5_pool 1 = exact check')
p.add_argument('--pm5_frame', type=int, default=200); p.add_argument('--pm5_beta', type=float, default=0.99); p.add_argument('--pm5_pool', type=int, default=0)
p.add_argument('--soap_v_transport', type=int, default=0, help='TEST (--opt soap): at each basis refresh, carry SOAP second moment v into the new basis by column-normalised squared overlaps '
               '(v_new = W_L^T v W_R, W = (Q_old^T Q_new)^2, float64) instead of SOAP re-sort by eigenvalue (2-D tensors preconditioned on both sides)')
p.add_argument('--pm4_bulk', type=int, default=0, help='TEST (--soap_kal_permode 4): bulk model. Per matrix, the r directions of largest step-to-step gradient fluctuation are tracked online '
               '(Oja, --kfd_beta; mostly the top curvature directions per the Swin chat). Their component is removed from the innovation before the per-mode statistics are formed, and the '
               'per-mode gains act only on the remainder (the bulk); the top component keeps the per-tensor gain. r = this flag. Correction form: exactly 0 when every mode is at the tensor gain')
p.add_argument('--pm4_shuffle', type=int, default=0, help='TEST (--soap_kal_permode 4): control; the per-mode gains are applied after a fresh random permutation across the modes of each tensor every step (same distribution of gains, no relation to the mode; own RNG)')
p.add_argument('--kal_stiff_kmin', type=float, default=0.001, help='TEST: lower clamp of the stiffness-scaled per-mode gain')
p.add_argument('--wd', type=float, default=0.01, help='baselines: decoupled decay coefficient (torch convention)')
p.add_argument('--stats_rows', type=int, default=0, help='KronQ: rows per factor update (0 = all tokens of the batch)')
p.add_argument('--kq_exclude', default='', help='KronQ: comma list of layer names given to AdamW instead (e.g. patch_embed,pos_embed,head,q,k)')
p.add_argument('--u_clamp', type=float, default=4.6, help='KronQ: clamp on the learned log-multiplier')
p.add_argument('--kq_ramp', type=float, default=0.0, help='KronQ TEST: ceiling on the log-multiplier u rises from --kq_ramp_c0 to the clamp over this fraction of the run (0 = off)')
p.add_argument('--kq_ramp_c0', type=float, default=0.0)
p.add_argument('--kq_order', type=float, default=0.0, help='KronQ TEST: per-mode ceiling c_t + q_t log(lam / lam_max), q_t fading from this value to 0 over the --kq_ramp fraction (0 = off)')
p.add_argument('--log_upd', type=int, default=0, help='every this many steps, log each parameter tensor\'s relative update |dW| / |W|')
p.add_argument('--tf32', type=int, default=1); p.add_argument('--seed', type=int, default=1); p.add_argument('--out', required=True)
a = p.parse_args()
KAL = dict(mode=a.kq_kalman, k=a.kal_k, k0=a.kal_k0, eta=a.kal_eta, kmin=a.kal_kmin, pair=a.kal_pair, pstart=a.kal_start)
try: GIT = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
except Exception: GIT = 'unknown'
torch.backends.cuda.matmul.allow_tf32 = bool(a.tf32); torch.backends.cudnn.allow_tf32 = bool(a.tf32)
WORLD = int(os.environ.get('WORLD_SIZE', '1')); RANK = int(os.environ.get('RANK', '0'))
if WORLD > 1:
    assert (a.opt == 'kronq' or a.polys) and not a.twin and a.kq_step != 'pm' and not a.kq_log_mult and a.batch % WORLD == 0, 'data parallel: plain KronQ path or --polys only'
    _lr_ = int(os.environ.get('LOCAL_RANK', '0')); torch.cuda.set_device(_lr_ % torch.cuda.device_count())
    dist.init_process_group(os.environ.get('DIST_BACKEND', 'nccl'))
    a.stats_rows = a.stats_rows // WORLD if a.stats_rows else 0
DEV = 'cuda'; torch.manual_seed(a.seed); T0 = time.time()
if RANK > 0: print = lambda *x, **k: None                 # rank 0 prints and writes
rows = []
def emit(metric, value, step=None): rows.append(dict(git=GIT, args=' '.join(sys.argv[1:]), opt=a.opt, step=step, metric=metric, value=value))

# ---------------- the shape
if a.embed and a.depth: E, D = a.embed, a.depth
else:
    tgt = a.flops if a.flops else a.budget * a.lead * 0.01
    if tgt <= 0: p.error('give --embed and --depth, or --flops / --budget')
    sh = SW.search([tgt], patch_size=a.patch, window_size=a.window, head_dim=a.head_dim)[float(tgt)]; E, D = sh.embed_dim, sh.depth
net = SW.build(E, D, head_dim=a.head_dim, patch_size=a.patch, window_size=a.window).to(DEV)
P = sum(q.numel() for q in net.parameters())
FL = SW.swin_forward_flops(embed_dim=E, depth=D, patch_size=a.patch, window_size=a.window)
print(f'swin embed {E} depth {D} heads {E // a.head_dim} aspect {E / D:.1f} params {P} forward flops {FL:.3e}', flush=True)
emit('shape', dict(embed=E, depth=D, heads=E // a.head_dim, aspect=E / D, params=P, flops=FL))

# ---------------- data: streamed from the HDF5 (as scale_study --turb_h5)
import h5py
_H5 = h5py.File(a.h5, 'r'); _OM = _H5['omega']; TL = a.lead; CH = _OM.chunks[0] if _OM.chunks else 1024; HW = _OM.shape[1:]
starts = np.arange(((a.train0 + CH - 1) // CH) * CH, a.train1 - CH - TL + 1, CH)
_rs = np.random.default_rng(1000 + a.seed)
_st = np.concatenate([_OM[c:c + 256].reshape(256, -1) for c in _rs.choice(starts, 8, replace=False)]).astype(np.float64)
TM, TS = float(_st.mean()), float(_st.std()); del _st
def pairs(c0):
    fr = (torch.from_numpy(np.asarray(_OM[c0:c0 + CH + TL], dtype=np.float32)) - TM) / TS
    x = fr[:-TL]; return x, fr[TL:] - x
_x0, _y0 = pairs(int(starts[0])); YSC = float(_y0.std()); del _x0, _y0
NTR = len(starts) * CH
XB = torch.empty(a.buffer * CH, *HW).pin_memory(); YB = torch.empty(a.buffer * CH, *HW).pin_memory()
_q = queue.Queue(maxsize=4); STAT = {'chunks': 0, 'wait': 0.0}
def _order():                                                     # the chunk order (deterministic in the seed)
    rng = np.random.default_rng(2000 + a.seed)
    while True:
        for c0 in rng.permutation(starts): yield int(c0)
REPL = max(1, int(round(CH / a.batch)))
_RES = torch.load(os.path.expandvars(a.resume), weights_only=False, map_location='cpu') if a.resume else None
_nrep = _RES['calls'] // REPL if _RES else 0                      # buffer replacements done before the saved step
def _loader(skip):
    it = _order()
    for _ in range(skip): next(it)                                  # chunks already consumed: skipped, not read
    for c0 in it:
        x, y = pairs(c0); _q.put((x, y / YSC))
threading.Thread(target=_loader, args=(a.buffer + _nrep,), daemon=True).start()
if _RES is None:
    for k in range(a.buffer):
        x, y = _q.get(); XB[k * CH:(k + 1) * CH] = x; YB[k * CH:(k + 1) * CH] = y
else:                                                               # exact resume: rebuild the buffer from the chunk order directly
    _it = _order(); _ord = [next(_it) for _ in range(a.buffer + _nrep)]
    for k in range(a.buffer):                                       # slot k holds the last chunk assigned to it
        last = [i for i in range(_nrep) if i % a.buffer == k]
        x, y = pairs(_ord[a.buffer + last[-1]] if last else _ord[k]); XB[k * CH:(k + 1) * CH] = x; YB[k * CH:(k + 1) * CH] = y / YSC
STAT['chunks'] = a.buffer + _nrep; _slot = [_nrep % a.buffer]; _calls = [_RES['calls'] if _RES else 0]
_gs = torch.Generator(device='cpu'); _gs.manual_seed(1000 + a.seed)
if _RES is not None: _gs.set_state(_RES['gs'])
def draw(m):
    _calls[0] += 1
    if _calls[0] % REPL == 0:
        t0 = time.time(); x, y = _q.get(); STAT['wait'] += time.time() - t0
        s0 = _slot[0] * CH; XB[s0:s0 + CH] = x; YB[s0:s0 + CH] = y; _slot[0] = (_slot[0] + 1) % a.buffer; STAT['chunks'] += 1
    idx = torch.randint(0, a.buffer * CH, (m,), generator=_gs)
    if WORLD > 1: idx = idx[RANK * m // WORLD:(RANK + 1) * m // WORLD]       # same global batch as one GPU; this rank's slice
    return XB[idx].to(DEV, non_blocking=True)[:, None], YB[idx].to(DEV, non_blocking=True)[:, None]
_vf = (torch.from_numpy(np.asarray(_OM[a.test0:a.test0 + a.nval + TL * (a.rollout + 1) + 1], dtype=np.float32)) - TM) / TS
XVA = _vf[:-TL].to(DEV)[:, None]; YVA = ((_vf[TL:] - _vf[:-TL]) / YSC).to(DEV)[:, None]; del _vf
print(f'h5 stream: {len(starts)} chunks of {CH} pairs ({NTR} pairs), buffer {a.buffer}, lead {TL}, YSC {YSC:.4g}, val {a.nval}', flush=True)

# ---------------- the optimizer
NOUT = HW[0] * HW[1]
if a.opt == 'kronq':
    gp = torch.Generator(device=DEV); gp.manual_seed(a.seed)
    if a.kal_transport: assert a.kq_kalman in ('adapt', 'fixed') and a.kq_step in ('adam', 'reg') and a.reg_r == 0, 'transport: Kalman adam step'
    if a.kq_swap: assert a.kq_step in ('adam', 'reg') and a.reg_r == 0
    if a.kq_kalman == 'order2': assert a.kq_step in ('adam', 'reg') and a.reg_r == 0 and WORLD >= 2 and WORLD % 2 == 0, 'order2: Adam step, no exploration, even number of ranks (split-half noise)'
    opt = (KronQKal2 if a.kq_kalman == 'order2' else {'adam': KronQAdam, 'adamu': KronQAdamU, 'long': KronQLong, 'pm': KronQPM, 'reg': KronQReg}.get(a.kq_step, KronQLM))(net, lr=a.lr, lr_adam=a.lr_adam, loss='mse', exclude=tuple(x for x in a.kq_exclude.split(',') if x), u_clamp=a.u_clamp, stream=not a.kq_exclude,   # with the embeddings excluded the streamed probe would stop at the first q layer and miss k, v
                   weight_decay=a.wd_abs, lam_scale=2.0 / NOUT,
                  probe=a.kq_probe, **(dict(b2=a.adam_b2, beta=a.kal_beta, trust=a.kal_trust, start=a.kal_start) if a.kq_kalman == 'order2' else dict(b2=a.adam_b2) if a.kq_step in ('adam', 'adamu') else dict(b2=a.adam_b2, r=a.reg_r, p=a.reg_p) if a.kq_step == 'reg' else dict(hz=a.kq_hz) if a.kq_step == 'long' else dict(bulk=a.pm_bulk, stiff=a.pm_stiff, b1s=a.pm_b1, b2s=a.pm_b2) if a.kq_step == 'pm' else {}), stats_rows=a.stats_rows, seed=a.seed, draw_probe=lambda shape: torch.randint(0, 2, shape, device=DEV, generator=gp).float() * 2 - 1)
    MLOG = MultLog(opt, a.kq_log_mult, a.kq_log_modes) if a.kq_log_mult else None
    if a.kq_swap: opt.h['reltol'] = -1.0                  # SOAP has no dead-mode mask: every mode of its basis moves
    print(f'kronq on {len(opt.kron_names)} layers; AdamW on {sum(q.numel() for g in opt.adam.param_groups for q in g["params"]) if opt.adam else 0} params', flush=True)
else:                                   # baselines: torch-style decoupled decay --wd (p *= 1 - lr wd) on matrices, none on gains / biases
    dec = [q for q in net.parameters() if q.dim() >= 2]; nod = [q for q in net.parameters() if q.dim() < 2]
    if a.opt == 'adamw':
        opt = torch.optim.AdamW([dict(params=dec, weight_decay=a.wd), dict(params=nod, weight_decay=0.0)], lr=a.lr, betas=(0.9, 0.999))
    elif a.opt == 'soap':               # third_party/soap, unmodified; settings as bench/cifar.py
        from soap import SOAP
        if a.soap_block > 0:                # TEST (2026-10-16): SOAP's G G^T statistics masked to diagonal blocks of --soap_block before every
            class SOAPB(SOAP):              # eigenbasis computation, so the basis is block-diagonal as KronQ's (blocks of 256)
                def _mask(self, mats):
                    for m in mats:
                        if len(m) == 0 or m.shape[0] <= a.soap_block: continue
                        i = torch.arange(m.shape[0], device=m.device) // a.soap_block; m.mul_((i[:, None] == i[None, :]).to(m.dtype))
                def get_orthogonal_matrix(self, mat): self._mask(mat); return super().get_orthogonal_matrix(mat)
                def get_orthogonal_matrix_QR(self, state, *args, **kw): self._mask(state['GG']); return super().get_orthogonal_matrix_QR(state, *args, **kw)
            SOAP = SOAPB
        if a.soap_kal:                      # TEST (2026-10-17): SOAP with ONLY its first moment replaced by the Kalman momentum of KronQ's
            _S0 = SOAP                      # --kq_kalman (one gain per parameter tensor, every tensor): C <- C + K (g - C) in SOAP's basis,
            class SOAPKal(_S0):             # m_hat = C / (1 - prod(1 - K)); adapt: K <- clip(K exp(eta <e_t, e_t-1> / <e_t, e_t>), kmin, 1)
                g1 = None                           # --soap_kal_permode 2: the first half-batch gradient per parameter (set by the loop)
                @torch.no_grad()            # (smoothed 0.9), K0 = --kal_k0; fixed: K = --kal_k (K = 1 - beta1 reproduces SOAP). The
                def step(self, closure=None):   # adaptation skips the step after each basis refresh (e_t-1 is in the old basis). Sync-free.
                    for group in self.param_groups:
                        for p in group["params"]:
                            if p.grad is None: continue
                            grad = p.grad; state = self.state[p]
                            if "step" not in state: state["step"] = 0
                            if "exp_avg" not in state:
                                state["exp_avg"] = torch.zeros_like(grad); state["exp_avg_sq"] = torch.zeros_like(grad)
                                k0 = a.kal_k0 if a.soap_kal == 'adapt' else a.kal_k
                                state["K"] = torch.full((), k0, device=grad.device); state["kprod"] = torch.ones((), device=grad.device)
                                state["ac"] = torch.zeros((), device=grad.device); state["bc"] = torch.full((), 1e-30, device=grad.device); state["eprev"] = None
                                if a.soap_kal_permode == 4 and grad.dim() == 2 and max(grad.shape) <= group['max_precond_dim']:
                                    # permode 4: the per-tensor adaptive rule run on every mode separately (same 0.9 / 0.1 smoothing,
                                    # --kal_eta, --kal_k0, --kal_kmin); no reference, no centring. Kv = gain, av / bv = smoothed e_t e_t-1 / e_t^2
                                    state["Kv"] = torch.full_like(grad, k0); state["av"] = torch.zeros_like(grad); state["bv"] = torch.full_like(grad, 1e-30)
                                if a.soap_kal_permode == 1 and grad.dim() == 2 and max(grad.shape) <= group['max_precond_dim']:
                                    state["delta"] = torch.zeros_like(grad)     # per-mode log-ratio to the tensor gain (2-D tensors only)
                                if a.soap_kal_permode == 2 and grad.dim() == 2 and max(grad.shape) <= group['max_precond_dim']:
                                    # model-based per-mode gain (KALMAN_PLAN.md section 4): per mode in SOAP's basis, c0 = average of e^2,
                                    # rr = average of the split-half noise (2 g1 - g)^2, Km = the gain used; per tensor: bH = 1 - 1 / H
                                    # (averaging horizon, from the measured basis lifetime), corr = prod bH (bias correction), n = steps
                                    state["c0"] = torch.zeros_like(grad); state["rr"] = torch.zeros_like(grad); state["Km"] = torch.full_like(grad, k0)
                                    state["bH"] = torch.full((), 1 - 1 / 20.0, device=grad.device); state["corr"] = torch.ones((), device=grad.device)
                                    state["n"] = torch.zeros((), device=grad.device); state["pm_s"] = torch.zeros((), device=grad.device)
                                if a.soap_kal_permode == 3 and grad.dim() == 2 and max(grad.shape) <= group['max_precond_dim']:
                                    # rotation-exact per-mode statistics (KALMAN_PLAN.md section 4, option A): the innovation E and the split-half
                                    # noise N = 2 g1 - g kept as left / right Gram matrices in weight space (EMAs, horizon --pm_h); per-mode values
                                    # c0_ij = a_i b_j / s with a = diag(Q_L^T L Q_L), b = diag(Q_R^T R Q_R), s = tr L (refreshed every 10 steps)
                                    o_, n_ = grad.shape; dev_ = grad.device
                                    for k_, d_ in (("Le", o_), ("Re", n_), ("Ln", o_), ("Rn", n_)): state[k_] = torch.zeros(d_, d_, device=dev_)
                                    state["Km"] = torch.full_like(grad, k0); state["corr"] = torch.ones((), device=dev_); state["n"] = torch.zeros((), device=dev_)
                                    state["pm_s"] = torch.zeros((), device=dev_); state["vecs"] = None
                            if 'Q' not in state:
                                self.init_preconditioner(grad, state, precondition_frequency=group['precondition_frequency'], precondition_1d=group['precondition_1d'],
                                                         shampoo_beta=(group['shampoo_beta'] if group['shampoo_beta'] >= 0 else group["betas"][1]),
                                                         max_precond_dim=group['max_precond_dim'], merge_dims=group["merge_dims"])
                                self.update_preconditioner(grad, state, max_precond_dim=group['max_precond_dim'], merge_dims=group["merge_dims"], precondition_1d=group["precondition_1d"])
                                continue
                            grad_projected = self.project(grad, state, merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim'])
                            exp_avg, exp_avg_sq = state["exp_avg"], state["exp_avg_sq"]; beta1, beta2 = group["betas"]
                            state["step"] += 1
                            e = grad_projected - exp_avg; K = state["K"]                       # ---- the only change: Kalman first moment
                            if a.soap_kal == 'fixed' and a.kal_ramp > 0:   # TEST control: a fixed SCHEDULE of the gain, no adaptation; log-linear
                                fr_ = min(1.0, (state["step"] - 1) / a.kal_ramp)   # from 1 - beta_start to 1 - beta_end over --kal_ramp steps
                                K = torch.full((), math.exp((1 - fr_) * math.log(1 - a.kal_b_start) + fr_ * math.log(1 - a.kal_b_end)), device=grad.device); state["K"] = K
                            if a.soap_kal == 'adapt':
                                fresh = (not state.get('refreshed_last', False)) if a.refresh_eps > 0 else ((state["step"] - 1) % state['precondition_frequency'] != 0 or state["step"] == 1)
                                if state["eprev"] is not None and fresh:
                                    bt_ = a.kal_smooth; ct_ = 0.1 if bt_ == 0.9 else 1 - bt_     # default keeps the original arithmetic exactly
                                    state["ac"].mul_(bt_).add_(ct_ * (e * state["eprev"]).sum()); state["bc"].mul_(bt_).add_(ct_ * (e * e).sum())
                                    kmin_t = a.kal_kmin                # --kal_floor_lr p: floor x (lr_t / lr_peak)^(-p), at most 1
                                    if a.kal_floor_lr != 0: kmin_t = min(1.0, a.kal_kmin * max(group["lr"] / a.lr, 1e-3) ** (-a.kal_floor_lr))
                                    K = (K * torch.exp(a.kal_eta * state["ac"] / state["bc"])).clamp(kmin_t, 1.0); state["K"] = K
                                if a.kal_hold_decay and state["step"] >= (1 - a.decay_frac) * a.steps:   # TEST: through the WSD decay
                                    K = torch.full((), a.kal_kmin, device=grad.device); state["K"] = K   # the gain is held at the floor
                                if state.get("Kv") is not None and a.pm4_frame:          # permode 4 in a stable frame (TEST)
                                    QL_, QR_ = state['Q'][0].float(), state['Q'][1].float()
                                    if state.get("Qs") is None or int(state["step"]) % a.pm4_frame == 1:   # (re)set the stable frame to SOAP's basis
                                        Qn_ = [QL_.clone(), QR_.clone()]
                                        if state.get("Qs") is not None:                    # carry the statistics into the new frame
                                            lK_ = torch.log(state["Kv"].double()); av_, bv_ = state["av"].double(), state["bv"].double()
                                            for ind, (qo, qn) in enumerate(zip(state["Qs"], Qn_)):
                                                W = (qo.double().T @ qn.double()).pow(2); W = W / W.sum(0, keepdim=True).clamp_min(1e-30)
                                                lK_, av_, bv_ = [torch.tensordot(t_, W, dims=([ind], [0])).movedim(-1, ind) for t_ in (lK_, av_, bv_)]
                                            state["Kv"] = torch.exp(lK_).clamp(a.kal_kmin, 1.0).to(state["Kv"].dtype); state["av"] = av_.to(state["av"].dtype); state["bv"] = bv_.to(state["bv"].dtype)
                                            for k_ in ("rho_snap", "lv_snap"): state.pop(k_, None)
                                        state["Qs"] = Qn_; state["es_prev"] = None
                                    A_ = state["Qs"][0].T @ QL_; B_ = QR_.T @ state["Qs"][1]; state["AB"] = (A_, B_)
                                    es_ = A_ @ e.float() @ B_
                                    if state["es_prev"] is not None:                    # statistics in the stable frame (no SOAP-refresh gap)
                                        b4_ = a.pm4_beta; c4_ = 0.1 if b4_ == 0.9 else 1 - b4_
                                        state["av"].mul_(b4_).add_(c4_ * es_ * state["es_prev"]); state["bv"].mul_(b4_).add_(c4_ * es_ * es_)
                                        if not a.pm4_pool: state["Kv"] = (state["Kv"] * torch.exp(a.kal_eta * state["av"] / state["bv"])).clamp(a.kal_kmin, 1.0)
                                    if a.pm4_pool and state["eprev"] is not None and fresh:    # check path: exactly in step with the tensor rule
                                        state["Kv"] = (state["Kv"] * torch.exp(a.kal_eta * state["ac"] / state["bc"])).clamp(a.kal_kmin, 1.0)
                                    state["es_prev"] = es_; state["es_now"] = es_
                                if state.get("Kv") is not None and a.pm4_bulk and not a.pm4_frame:   # bulk model: remove the tracked top directions
                                    mgb_ = dict(merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim'])
                                    gwb_ = grad.float().flatten(); rb_ = a.pm4_bulk
                                    if "Ub" not in state:
                                        gb_ = torch.Generator(device=gwb_.device); gb_.manual_seed(991 + gwb_.numel())
                                        state["Ub"] = torch.linalg.qr(torch.randn(gwb_.numel(), rb_, device=gwb_.device, generator=gb_))[0]
                                        state["gbprev"] = None; state["dnb"] = torch.zeros((), device=gwb_.device); state["ebprev"] = None
                                    if state["gbprev"] is not None:
                                        db_ = gwb_ - state["gbprev"]; state["dnb"].mul_(a.kfd_beta).add_((1 - a.kfd_beta) * (db_ * db_).sum())
                                        state["Ub"] = torch.linalg.qr(state["Ub"] + (1 - a.kfd_beta) * torch.outer(db_, db_ @ state["Ub"]) / state["dnb"].clamp_min(1e-30))[0]
                                    state["gbprev"] = gwb_.clone()
                                    Ewb_ = self.project_back(e, state, **mgb_).float().flatten()
                                    etop_ = self.project((state["Ub"] @ (state["Ub"].T @ Ewb_)).view_as(grad).to(grad.dtype), state, **mgb_).float()
                                    state["e_bulk"] = (e.float() - etop_).to(e.dtype)
                                if state.get("Kv") is not None and a.pm4_bulk and not a.pm4_frame:
                                    eb_, ebp_ = state["e_bulk"], state["ebprev"]
                                    if ebp_ is not None and fresh:
                                        b4_ = a.pm4_beta; c4_ = 0.1 if b4_ == 0.9 else 1 - b4_
                                        state["av"].mul_(b4_).add_(c4_ * eb_ * ebp_); state["bv"].mul_(b4_).add_(c4_ * eb_ * eb_)
                                        if not a.pm4_pool: state["Kv"] = (state["Kv"] * torch.exp(a.kal_eta * state["av"] / state["bv"])).clamp(a.kal_kmin, 1.0)
                                    if a.pm4_pool and state["eprev"] is not None and fresh:
                                        state["Kv"] = (state["Kv"] * torch.exp(a.kal_eta * state["ac"] / state["bc"])).clamp(a.kal_kmin, 1.0)
                                    state["ebprev"] = eb_.clone()
                                elif state.get("Kv") is not None and not a.pm4_frame and state["eprev"] is not None and fresh:   # permode 4
                                    b4_ = a.pm4_beta; c4_ = 0.1 if b4_ == 0.9 else 1 - b4_     # default keeps the original arithmetic exactly
                                    state["av"].mul_(b4_).add_(c4_ * e * state["eprev"]); state["bv"].mul_(b4_).add_(c4_ * e * e)
                                    if a.pm4_pool: state["Kv"] = (state["Kv"] * torch.exp(a.kal_eta * state["ac"] / state["bc"])).clamp(a.kal_kmin, 1.0)   # check path
                                    else: state["Kv"] = (state["Kv"] * torch.exp(a.kal_eta * state["av"] / state["bv"])).clamp(a.kal_kmin, 1.0)
                                if state.get("delta") is not None and state["eprev"] is not None and fresh:
                                    ep = state["eprev"]; rho = e * ep / (e * e + ep * ep + 1e-30)     # per-mode lag signal, layer mean removed
                                    state["delta"].add_(a.kal_pm_eta * (rho - rho.mean())).clamp_(-4.0, 4.0)
                                state["eprev"] = e.clone()
                            Km = (K * torch.exp(state["delta"])).clamp(a.kal_kmin, 1.0) if state.get("delta") is not None else K
                            if state.get("Kv") is not None and (a.pm4_frame or a.pm4_bulk): Km = K      # permode 4 in a stable frame / bulk model: correction added below
                            elif state.get("Kv") is not None:                          # permode 4
                                Km = state["Kv"]
                                if a.pm4_rel:                           # diagnostic: per-mode pattern only, overall level from the tensor rule
                                    lg_ = torch.log(Km); Km = (K * torch.exp(lg_ - lg_.mean())).clamp(a.pm4_rel_kmin, 1.0)
                                if a.pm4_shuffle:                       # control: same gains, assigned to random modes each step
                                    if not hasattr(self, "_g4"): self._g4 = torch.Generator(device=Km.device); self._g4.manual_seed(12345)
                                    Km = Km.flatten()[torch.randperm(Km.numel(), generator=self._g4, device=Km.device)].view_as(Km)
                            if state.get("c0") is not None:            # ---- model-based per-mode gain, shrunk toward the tensor gain
                                g1p = self.project(self.g1[id(p)], state, merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim'])
                                bH = state["bH"]; state["corr"].mul_(bH); state["n"].add_(1); den_ = (1 - state["corr"]).clamp_min(1e-12)
                                state["c0"].mul_(bH).add_((1 - bH) * e * e); state["rr"].mul_(bH).add_((1 - bH) * (2 * g1p - grad_projected) ** 2)
                                c0h = state["c0"] / den_; rh = (state["rr"] / den_).clamp_min(1e-30); Ku = state["Km"]
                                qh = Ku * (2 - Ku) * c0h - 2 * Ku * rh                    # q by covariance matching (exact for a fixed gain)
                                KT = K.clamp(max=1 - 1e-6); phiT = KT * KT / (1 - KT)     # drift / noise ratio implied by the tensor gain
                                ok_ = qh > 0                                              # q-hat <= 0: no usable estimate; the mode stays at K_T
                                nok = ok_.sum().clamp_min(1)
                                qf = torch.where(ok_, qh, phiT * rh)
                                ell = torch.log(qf / rh / phiT)                           # log of the mode's ratio relative to the tensor's
                                ell = torch.where(ok_, ell - (ell * ok_).sum() / nok, torch.zeros_like(ell))   # mean removed over usable modes
                                vl = ((Ku * (2 - Ku) * c0h) / qf) ** 2 * 2 * (1 - bH)     # variance of ell (delta method), as a ratio before squaring (fp32 underflow)
                                vb = ((ell * ell * ok_).sum() / nok - (vl * ok_).sum() / nok).clamp_min(0)   # true spread across usable modes
                                sh = torch.where(ok_, vb / (vb + vl), torch.zeros_like(vl))   # shrinkage weight from the mode's own reliability
                                if a.pm_force_s0: sh = torch.zeros_like(sh)
                                phi = phiT * torch.exp(sh * ell)
                                Kn = ((-phi + torch.sqrt(phi * phi + 4 * phi)) / 2).clamp(a.kal_kmin, 1.0)
                                Km = torch.where(state["n"] >= 10, Kn, K.expand_as(Kn)); state["Km"] = Km; state["pm_s"] = sh.mean()
                                if a.pm_force_s0: Km = K                  # check: exactly the tensor gain (the formula above returns it only to rounding)
                            if state.get("Le") is not None:            # ---- option A: per-mode gain from rotation-exact factored statistics
                                bH = 1 - 1 / a.pm_h; mg = dict(merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim'])
                                Ew = self.project_back(e, state, **mg).float(); Nw = (2 * self.g1[id(p)] - grad).float()
                                state["Le"].mul_(bH).add_(Ew @ Ew.T, alpha=1 - bH); state["Re"].mul_(bH).add_(Ew.T @ Ew, alpha=1 - bH)
                                state["Ln"].mul_(bH).add_(Nw @ Nw.T, alpha=1 - bH); state["Rn"].mul_(bH).add_(Nw.T @ Nw, alpha=1 - bH)
                                state["corr"].mul_(bH); state["n"].add_(1)
                                if state["vecs"] is None or (state.get('refreshed_last', False) if a.refresh_eps > 0 else (state["step"] - 1) % state['precondition_frequency'] == 0):   # project onto the current basis
                                    QL, QR = state['Q'][0].float(), state['Q'][1].float(); dg = lambda M, Q: ((M @ Q) * Q).sum(0).clamp_min(0)
                                    state["vecs"] = (dg(state["Le"], QL), dg(state["Re"], QR), torch.trace(state["Le"]).clamp_min(1e-30),
                                                     dg(state["Ln"], QL), dg(state["Rn"], QR), torch.trace(state["Ln"]).clamp_min(1e-30))
                                ae, be, se, an, bn, sn = state["vecs"]; den_ = (1 - state["corr"]).clamp_min(1e-12)
                                c0h = ae[:, None] * be[None, :] / se / den_; rh = (an[:, None] * bn[None, :] / sn / den_).clamp_min(1e-30)
                                Ku = state["Km"]; o_, n_ = c0h.shape
                                qh = Ku * (2 - Ku) * c0h - 2 * Ku * rh                    # covariance matching, per mode
                                KT = K.clamp(max=1 - 1e-6); phiT = KT * KT / (1 - KT)
                                pool = 2 * (1 / (a.pm_h * n_) + 1 / (a.pm_h * o_))       # rows pooled over n_ columns, columns over o_ rows
                                ok_ = qh > 0; nok = ok_.sum().clamp_min(1); qf = torch.where(ok_, qh, phiT * rh)
                                ell = torch.log(qf / rh / phiT)
                                ell = torch.where(ok_, ell - (ell * ok_).sum() / nok, torch.zeros_like(ell))   # only differences between modes
                                # variance of ell (delta method) as ratios before squaring: the raw variances (~1e-25 and below) underflow fp32
                                vl = (((Ku * (2 - Ku) * c0h) / qf) ** 2 + ((2 * Ku * rh) / qf) ** 2) * pool
                                vb = ((ell * ell * ok_).sum() / nok - (vl * ok_).sum() / nok).clamp_min(0)
                                sh = torch.where(ok_, vb / (vb + vl), torch.zeros_like(vl))
                                if a.pm_force_s0: sh = torch.zeros_like(sh)
                                phi = phiT * torch.exp(sh * ell); Kn = ((-phi + torch.sqrt(phi * phi + 4 * phi)) / 2).clamp(a.kal_kmin, 1.0)
                                Km = torch.where(state["n"] >= 10, Kn, K.expand_as(Kn)); state["Km"] = Km; state["pm_s"] = sh.mean()
                                if a.pm_force_s0: Km = K
                            if a.kal_stiff is not None and exp_avg_sq.dim() == 2:   # ---- stiffness-scaled per-mode gain (TEST, 2026-10-17)
                                live = exp_avg_sq > 0                                    # v from the previous step; step 1: all zero, Km = K
                                if bool(live.any()):
                                    lv = torch.log(exp_avg_sq.clamp_min(1e-30)); lref = (lv * live).sum() / live.sum()
                                    Km = (K * torch.exp(a.kal_stiff * (lv - lref))).clamp(a.kal_stiff_kmin, 1.0)
                                    Km = torch.where(live, Km, K.expand_as(Km))
                                else: Km = K.expand_as(exp_avg_sq)
                                state["Km_st"] = Km
                            exp_avg.add_(Km * e); state["kprod"].mul_(1 - K)                   # bias correction from the tensor gain
                            if state.get("Kv") is not None and a.pm4_bulk and not a.pm4_frame and state.get("e_bulk") is not None:
                                Dkb_ = state["Kv"] - K
                                if bool((Dkb_ != 0).any()): exp_avg.add_((Dkb_ * state["e_bulk"]).to(exp_avg.dtype))   # per-mode gains on the bulk part only
                            if a.pm5 and a.soap_kal == 'adapt' and grad.dim() == 2 and len(state['Q']) == 2 and all(len(q_) for q_ in state['Q']):
                                QL_, QR_ = state['Q'][0].float(), state['Q'][1].float(); o5_, n5_ = grad.shape; dv_ = grad.device
                                if state.get("Qs5") is None or int(state["step"]) % a.pm5_frame == 1:     # (re)set the stable frame
                                    Qn_ = [QL_.clone(), QR_.clone()]
                                    if state.get("Qs5") is None:
                                        state["al5"] = torch.zeros(o5_, device=dv_); state["be5"] = torch.zeros(n5_, device=dv_)
                                        for k_, d_ in (("ar5", o5_), ("br5", o5_), ("ac5", n5_), ("bc5", n5_), ("cr5", o5_), ("rr5", o5_), ("cc5", n5_), ("rc5", n5_)): state[k_] = torch.zeros(d_, device=dv_)
                                        state["n5"] = torch.zeros((), device=dv_)
                                    else:                               # carry the row / column vectors into the new frame
                                        for ind, (qo, qn) in enumerate(zip(state["Qs5"], Qn_)):
                                            W = (qo.double().T @ qn.double()).pow(2); W = W / W.sum(0, keepdim=True).clamp_min(1e-30)
                                            ks_ = ("al5", "ar5", "br5", "cr5", "rr5") if ind == 0 else ("be5", "ac5", "bc5", "cc5", "rc5")
                                            for k_ in ks_: state[k_] = (state[k_].double() @ W).float()
                                    state["Qs5"] = Qn_; state["es5_prev"] = None
                                A5_ = state["Qs5"][0].T @ QL_; B5_ = QR_.T @ state["Qs5"][1]
                                es5_ = A5_ @ e.float() @ B5_; bb_ = a.pm5_beta
                                K5_ = torch.exp(state["al5"][:, None] + state["be5"][None, :]).clamp(a.kal_kmin, 1.0)
                                if a.pm5 == 1 and state["es5_prev"] is not None and not a.pm5_pool:
                                    pr_ = es5_ * state["es5_prev"]; sq_ = es5_ * es5_
                                    state["ar5"].mul_(0.9).add_(0.1 * pr_.sum(1)); state["br5"].mul_(0.9).add_(0.1 * sq_.sum(1))
                                    state["ac5"].mul_(0.9).add_(0.1 * pr_.sum(0)); state["bc5"].mul_(0.9).add_(0.1 * sq_.sum(0))
                                    lo_ = 0.5 * math.log(a.kal_kmin)
                                    state["al5"] = (state["al5"] + 0.5 * a.kal_eta * state["ar5"] / state["br5"].clamp_min(1e-30)).clamp(lo_, 0.0)
                                    state["be5"] = (state["be5"] + 0.5 * a.kal_eta * state["ac5"] / state["bc5"].clamp_min(1e-30)).clamp(lo_, 0.0)
                                if a.pm5 == 2 and not a.pm5_pool:       # direct drift-to-noise from the split backward
                                    g1p5_ = self.project(self.g1[id(p)], state, merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim']).float()
                                    rs_ = (A5_ @ (2 * g1p5_ - grad_projected.float()) @ B5_) ** 2; sq_ = es5_ * es5_
                                    wq_ = K5_ * (2 - K5_) * sq_; wr_ = 2 * K5_ * rs_                     # per mode: q = K(2-K) e^2 - 2 K r (covariance matching)
                                    state["cr5"].mul_(bb_).add_((1 - bb_) * (wq_ - wr_).sum(1)); state["rr5"].mul_(bb_).add_((1 - bb_) * rs_.sum(1))
                                    state["cc5"].mul_(bb_).add_((1 - bb_) * (wq_ - wr_).sum(0)); state["rc5"].mul_(bb_).add_((1 - bb_) * rs_.sum(0)); state["n5"].add_(1)
                                    if float(state["n5"]) >= 20:
                                        Ks_ = lambda ph: ((-ph + torch.sqrt(ph * ph + 4 * ph)) / 2).clamp(a.kal_kmin, 1.0)
                                        kr_ = Ks_((state["cr5"] / state["rr5"].clamp_min(1e-30)).clamp_min(0)); kc_ = Ks_((state["cc5"] / state["rc5"].clamp_min(1e-30)).clamp_min(0))
                                        ka_ = Ks_((state["cr5"].sum() / state["rr5"].sum().clamp_min(1e-30)).clamp_min(0))
                                        state["al5"] = torch.log(kr_) - 0.5 * torch.log(ka_); state["be5"] = torch.log(kc_) - 0.5 * torch.log(ka_)
                                if a.pm5_pool:                          # check path: every mode exactly at the tensor gain
                                    state["al5"] = torch.full((o5_,), float(torch.log(K)), device=dv_); state["be5"] = torch.zeros(n5_, device=dv_)
                                    K5_ = K.expand(o5_, n5_)
                                else: K5_ = torch.exp(state["al5"][:, None] + state["be5"][None, :]).clamp(a.kal_kmin, 1.0)
                                state["es5_prev"] = es5_; state["K5_stat"] = (float(K5_.min()), float(K5_.median()), float(K5_.max()), float((K5_ <= a.kal_kmin * 1.0001).float().mean()))
                                Dk_ = K5_ - K
                                if bool((Dk_ != 0).any()): exp_avg.add_((A5_.T @ (Dk_ * es5_) @ B5_.T).to(exp_avg.dtype))
                            if a.kfd_rank > 0 and a.soap_kal == 'adapt' and grad.dim() == 2 and len(state['Q']) == 2 and all(len(q_) for q_ in state['Q']):
                                mg_ = dict(merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim'])
                                gw_ = grad.float().flatten(); r_ = a.kfd_rank
                                if "U" not in state:
                                    g_ = torch.Generator(device=gw_.device); g_.manual_seed(777 + gw_.numel())
                                    state["U"] = torch.linalg.qr(torch.randn(gw_.numel(), r_, device=gw_.device, generator=g_))[0]
                                    state["KU"] = torch.full((r_,), float(K), device=gw_.device); state["aU"] = torch.zeros(r_, device=gw_.device)
                                    state["bU"] = torch.full((r_,), 1e-30, device=gw_.device); state["uprev"] = None; state["gwprev"] = None; state["dn"] = torch.zeros((), device=gw_.device)
                                if state["gwprev"] is not None:         # Oja step on the fluctuation d_t, normalised by its running energy
                                    d_ = gw_ - state["gwprev"]; state["dn"].mul_(a.kfd_beta).add_((1 - a.kfd_beta) * (d_ * d_).sum())
                                    U_ = state["U"] + (1 - a.kfd_beta) * torch.outer(d_, d_ @ state["U"]) / state["dn"].clamp_min(1e-30)
                                    state["U"] = torch.linalg.qr(U_)[0]
                                state["gwprev"] = gw_.clone()
                                Ew_ = self.project_back(e, state, **mg_).float().flatten(); u_ = state["U"].T @ Ew_
                                if a.kfd_pool: state["KU"] = K.expand(r_).clone().float()
                                elif state["uprev"] is not None and fresh:
                                    state["aU"].mul_(0.9).add_(0.1 * u_ * state["uprev"]); state["bU"].mul_(0.9).add_(0.1 * u_ * u_)
                                    state["KU"] = (state["KU"] * torch.exp(a.kal_eta * state["aU"] / state["bU"])).clamp(a.kal_kmin, 1.0)
                                state["uprev"] = u_
                                Dk_ = state["KU"] - K
                                if bool((Dk_ != 0).any()):
                                    corr_ = (state["U"] @ (Dk_ * u_)).view_as(grad)
                                    exp_avg.add_(self.project(corr_.to(grad.dtype), state, **mg_).to(exp_avg.dtype))
                            if state.get("Kv") is not None and a.pm4_frame and state.get("es_now") is not None:
                                A_, B_ = state["AB"]; Dk_ = state["Kv"] - K
                                if bool((Dk_ != 0).any()): exp_avg.add_((A_.T @ (Dk_ * state["es_now"]) @ B_.T).to(exp_avg.dtype))
                            if a.soap_v_gain == 'adapt' and exp_avg_sq.dim() <= 2:   # ---- adapted second-moment gain (TEST, 2026-10-17)
                                g2v = grad_projected.square()
                                if "Kv2" not in state:
                                    state["Kv2"] = torch.full((), 1.0 - beta2, device=g2v.device); state["vprod"] = torch.ones((), device=g2v.device)
                                    state["ac2"] = torch.zeros((), device=g2v.device); state["bc2"] = torch.full((), 1e-30, device=g2v.device)
                                    state["vref"] = g2v.clone(); state["uprev"] = None
                                else: state["vref"].mul_(a.vg_ref).add_(g2v, alpha=1 - a.vg_ref)
                                vhat_ = exp_avg_sq / (1 - state["vprod"]).clamp_min(1e-12) if bool(state["vprod"] < 1) else torch.zeros_like(exp_avg_sq)
                                u_ = (g2v - vhat_) / state["vref"].clamp_min(1e-30)
                                fresh_v = (not state.get('refreshed_last', False)) if a.refresh_eps > 0 else ((state["step"] - 1) % state['precondition_frequency'] != 0 or state["step"] == 1)
                                if state["uprev"] is not None and fresh_v and a.vg_eta != 0:
                                    state["ac2"].mul_(0.9).add_(0.1 * (u_ * state["uprev"]).sum()); state["bc2"].mul_(0.9).add_(0.1 * (u_ * u_).sum())
                                    state["Kv2"] = (state["Kv2"] * torch.exp(a.vg_eta * state["ac2"] / state["bc2"])).clamp(a.vg_kmin, 1.0)
                                state["uprev"] = u_
                                if a.vg_eta == 0: exp_avg_sq.mul_(beta2).add_(g2v, alpha=(1.0 - beta2))   # check path: SOAP's arithmetic
                                else: exp_avg_sq.add_(state["Kv2"] * (g2v - exp_avg_sq))
                                state["vprod"].mul_(1 - state["Kv2"])
                            else:
                                exp_avg_sq.mul_(beta2).add_(grad_projected.square(), alpha=(1.0 - beta2))
                            denom = exp_avg_sq.sqrt().add_(group["eps"])
                            if a.soap_v != 'adam' and grad_projected.dim() == 2 and len(state['Q']) == 2 and all(len(q_) for q_ in state['Q']):
                                g2 = grad_projected.float().square()
                                if a.soap_v == 'adafactor':             # rank-1 second moment in the rotated basis (sorted like v at refresh)
                                    if "vr" not in state: state["vr"] = torch.zeros(g2.shape[0], device=g2.device); state["vc"] = torch.zeros(g2.shape[1], device=g2.device)
                                    state["vr"].mul_(beta2).add_(g2.sum(1), alpha=1 - beta2); state["vc"].mul_(beta2).add_(g2.sum(0), alpha=1 - beta2)
                                    vh = state["vr"][:, None] * state["vc"][None, :] / state["vr"].sum().clamp_min(1e-30)
                                else:                                   # Kronecker eigenvalues of SOAP's factors (weight-space EMAs, rotation-exact)
                                    bs = state['shampoo_beta']; QL, QR = state['Q'][0].float(), state['Q'][1].float(); L_, R_ = state['GG'][0].float(), state['GG'][1].float()
                                    lL = bs * ((L_ @ QL) * QL).sum(0).clamp_min(0) + (1 - bs) * g2.sum(1)
                                    lR = bs * ((R_ @ QR) * QR).sum(0).clamp_min(0) + (1 - bs) * g2.sum(0)
                                    vh = lL[:, None] * lR[None, :] / lL.sum().clamp_min(1e-30)
                                lv_, lh_ = torch.log(exp_avg_sq.float().clamp_min(1e-30)).flatten(), torch.log(vh.clamp_min(1e-30)).flatten()
                                rt_ = (exp_avg_sq.float() / vh.clamp_min(1e-30)).flatten()      # step multiplier vs Adam = sqrt of this
                                state["v_cmp"] = (float((vh.mean() / exp_avg_sq.float().mean().clamp_min(1e-30))), float(torch.corrcoef(torch.stack([lv_, lh_]))[0, 1]),
                                                  float(torch.quantile(rt_[:2**24], 0.99)), float(rt_.max()))
                                denom = vh.to(exp_avg_sq.dtype).sqrt().add_(group["eps"])
                            step_size = group["lr"]
                            if group["correct_bias"]:
                                bias_correction2 = (1.0 - state["vprod"]) if ("vprod" in state and a.vg_eta != 0) else 1.0 - beta2 ** (state["step"])
                                step_size = step_size * (bias_correction2 ** .5) / (1.0 - state["kprod"])       # ---- (was 1 - beta1^t)
                            norm_grad = self.project_back(exp_avg / denom, state, merge_dims=group["merge_dims"], max_precond_dim=group['max_precond_dim'])
                            if group["normalize_grads"]: norm_grad = norm_grad / (1e-30 + torch.mean(norm_grad ** 2) ** 0.5)
                            p.add_(norm_grad * (-step_size))
                            if group["weight_decay"] > 0.0: p.add_(p, alpha=(-group["lr"] * group["weight_decay"]))
                            self.update_preconditioner(grad, state, max_precond_dim=group['max_precond_dim'], merge_dims=group["merge_dims"], precondition_1d=group["precondition_1d"])
                    return None
                REFRESH_N = [0, 0]                                 # --refresh_eps: refreshes, refresh checks
                _rgen = None
                def _offdiag(self, state):                         # off-diagonal energy share of Q^T GG Q, from sampled columns (largest side)
                    if SOAPKal._rgen is None: SOAPKal._rgen = torch.Generator(device=state['exp_avg'].device); SOAPKal._rgen.manual_seed(5150)
                    e_ = 0.0
                    for m, o in zip(state['GG'], state['Q']):
                        if len(m) == 0: continue
                        m, o = m.float(), o.float(); idx = torch.randint(0, o.shape[1], (min(a.refresh_cols, o.shape[1]),), device=o.device, generator=SOAPKal._rgen)
                        c_ = o[:, idx]; mc = m @ c_; d_ = (mc * c_).sum(0); r_ = mc.pow(2).sum(0)
                        e_ = max(e_, float(1 - d_.pow(2).sum() / r_.sum().clamp_min(1e-30)))
                    return e_
                def update_preconditioner(self, grad, state, max_precond_dim=10000, merge_dims=False, precondition_1d=False):
                    if a.refresh_eps <= 0 or state.get('Q') is None or state['step'] == 0:
                        super().update_preconditioner(grad, state, max_precond_dim=max_precond_dim, merge_dims=merge_dims, precondition_1d=precondition_1d)
                        if a.refresh_eps > 0 and state.get('Q') is not None and 'eps_post' not in state:
                            state['eps_post'] = self._offdiag(state); state['last_ref'] = state['step']; state['refreshed_last'] = False
                        return
                    f0_ = state['precondition_frequency']; state['precondition_frequency'] = 10 ** 9   # factors updated, no fixed-clock refresh
                    super().update_preconditioner(grad, state, max_precond_dim=max_precond_dim, merge_dims=merge_dims, precondition_1d=precondition_1d)
                    state['precondition_frequency'] = f0_
                    if not any(len(m) for m in state['GG']): state['refreshed_last'] = False; return
                    eps_ = self._offdiag(state); since = state['step'] - state.get('last_ref', 0); SOAPKal.REFRESH_N[1] += 1
                    if eps_ - state.get('eps_post', 0.0) > a.refresh_eps or since >= a.refresh_max:
                        state['exp_avg'] = self.project_back(state['exp_avg'], state, merge_dims=merge_dims, max_precond_dim=max_precond_dim)
                        state['Q'] = self.get_orthogonal_matrix_QR(state, max_precond_dim, merge_dims)
                        state['exp_avg'] = self.project(state['exp_avg'], state, merge_dims=merge_dims, max_precond_dim=max_precond_dim)
                        state['eps_post'] = self._offdiag(state); state['last_ref'] = state['step']; state['refreshed_last'] = True; SOAPKal.REFRESH_N[0] += 1
                    else: state['refreshed_last'] = False
                def get_orthogonal_matrix_QR(self, state, max_precond_dim=10000, merge_dims=False):
                    d = state.get("delta")                # permode 1: the deviation follows SOAP's own mode bookkeeping (the sort it applies to v)
                    if state.get("Le") is not None:       # permode 3: only the cached per-mode gain is per mode; it follows the sort
                        for ind, (m, o) in enumerate(zip(state['GG'], state['Q'])):
                            if len(m) == 0: continue
                            m, o = m.float(), o.float(); state["Km"] = state["Km"].index_select(ind, torch.argsort(torch.diag(o.T @ m @ o), descending=True))
                        state["vecs"] = None
                    if state.get("vref") is not None and state["vref"].dim() == 2:   # --soap_v_gain: per-mode reference and last u follow SOAP's sort of v
                        for ind, (m, o) in enumerate(zip(state['GG'], state['Q'])):
                            if len(m) == 0: continue
                            m, o = m.float(), o.float(); si = torch.argsort(torch.diag(o.T @ m @ o), descending=True)
                            state["vref"] = state["vref"].index_select(ind, si)
                            if state["uprev"] is not None: state["uprev"] = state["uprev"].index_select(ind, si)
                    if state.get("vr") is not None:       # --soap_v adafactor: row / column statistics follow SOAP's sort of v
                        for ind, (m, o) in enumerate(zip(state['GG'], state['Q'])):
                            if len(m) == 0: continue
                            m, o = m.float(), o.float(); si = torch.argsort(torch.diag(o.T @ m @ o), descending=True)
                            k_ = "vr" if ind == 0 else "vc"; state[k_] = state[k_].index_select(0, si)
                    if state.get("Kv") is not None and not a.pm4_transport and not a.pm4_frame:   # permode 4: per-mode gain and sums are per coordinate like v; same sort as v
                        for ind, (m, o) in enumerate(zip(state['GG'], state['Q'])):
                            if len(m) == 0: continue
                            m, o = m.float(), o.float(); si = torch.argsort(torch.diag(o.T @ m @ o), descending=True)
                            for k_ in ("Kv", "av", "bv", "rho_snap", "lv_snap"):
                                if k_ in state: state[k_] = state[k_].index_select(ind, si)
                    if d is not None:
                        for ind, (m, o) in enumerate(zip(state['GG'], state['Q'])):
                            if len(m) == 0: continue
                            m, o = m.float(), o.float(); d = d.index_select(ind, torch.argsort(torch.diag(o.T @ m @ o), descending=True))
                        state["delta"] = d
                    Qold = [q_.float().clone() if len(q_) else q_ for q_ in state['Q']] if (state.get("c0") is not None or (state.get("Kv") is not None and a.pm4_transport)) else None
                    vt_ = a.soap_v_transport and state['exp_avg_sq'].dim() == 2 and len(state['Q']) == 2 and all(len(q_) for q_ in state['Q'])
                    if vt_: Qv_ = [q_.double().clone() for q_ in state['Q']]; v0_ = state['exp_avg_sq'].double().clone()
                    out_ = super().get_orthogonal_matrix_QR(state, max_precond_dim, merge_dims)
                    if vt_:                                   # --soap_v_transport: replace SOAP's re-sort of v by the overlap transport
                        vv_ = v0_
                        for ind, (qo, qn) in enumerate(zip(Qv_, out_)):
                            W = (qo.T @ qn.double()).pow(2); W = W / W.sum(0, keepdim=True).clamp_min(1e-30)
                            vv_ = torch.tensordot(vv_, W, dims=([ind], [0])).movedim(-1, ind)
                        state['exp_avg_sq'] = vv_.to(state['exp_avg_sq'].dtype)
                    if Qold is not None and state.get("Kv") is not None and a.pm4_transport:   # permode 4 transport (TEST)
                        lK_ = torch.log(state["Kv"].double()); av_, bv_ = state["av"].double(), state["bv"].double()   # float64: TF32 matmuls (--tf32 1) err ~1e-4
                        for ind, (qo, qn) in enumerate(zip(Qold, out_)):
                            if len(qo) == 0: continue
                            W = (qo.double().T @ qn.double()).pow(2)  # rows: old modes, columns: new modes
                            W = W / W.sum(0, keepdim=True).clamp_min(1e-30)   # columns sum to 1 exactly (SOAP's Q is orthonormal only to ~1e-4)
                            lK_, av_, bv_ = [torch.tensordot(t_, W, dims=([ind], [0])).movedim(-1, ind) for t_ in (lK_, av_, bv_)]
                        state["Kv"] = torch.exp(lK_).clamp(a.kal_kmin, 1.0).to(state["Kv"].dtype); state["av"] = av_.to(state["av"].dtype); state["bv"] = bv_.to(state["bv"].dtype)
                        for k_ in ("rho_snap", "lv_snap"): state.pop(k_, None)   # logging snapshots belong to the old basis
                    if Qold is not None and state.get("c0") is not None:   # permode 2: carry c0, rr, Km into the new basis by the squared overlaps
                        ipr = torch.ones((), device=state["c0"].device)   # W = (Q_old^T Q_new)^2 (each new mode a weighted mean of old
                        for ind, (qo, qn) in enumerate(zip(Qold, out_)):  # ones); the information kept per refresh is the mean over new
                            if len(qo) == 0: continue                     # modes of sum_old W^2 (1 = permutation only, 1/k = mixed over k)
                            W = (qo.T @ qn.float()).pow(2)
                            for k_ in ("c0", "rr", "Km"):
                                state[k_] = torch.tensordot(state[k_], W, dims=([ind], [0])).movedim(-1, ind)
                            ipr = ipr * W.pow(2).sum(0).mean()
                        rate = -torch.log(ipr.clamp(1e-6, 1.0)) / state['precondition_frequency']
                        H = (1.0 / rate.clamp_min(1e-12)).clamp(10.0, 1000.0); state["bH"] = 1 - 1 / H
                    return out_
            SOAP = SOAPKal
        # the position-embedding conv sees only the fixed coordinate grid, so its input-side factor is near singular and SOAP's
        # update on it grew ~10x per step (2026-10-16, any lr); that one tensor gets SOAP's unpreconditioned path (Adam)
        pe = [net.pos_embed.weight]; dec = [q for q in dec if q is not net.pos_embed.weight]
        opt = SOAP([dict(params=dec, weight_decay=a.wd), dict(params=pe, weight_decay=a.wd, max_precond_dim=1, merge_dims=False),
                    dict(params=nod, weight_decay=0.0)], lr=a.lr, betas=(a.soap_b1, 0.95), precondition_frequency=10, merge_dims=True,
                   **(dict(shampoo_beta=a.soap_shampoo_beta) if a.soap_shampoo_beta >= 0 else {}))
    else:                               # third_party/muon, unmodified: Muon on the block matrices, AdamW (--lr_adam) on embeddings, head, gains, biases
        from muon import SingleDeviceMuonWithAuxAdam
        hid = [q for n_, q in net.named_parameters() if q.dim() == 2 and n_.startswith('blocks.')]; hs = {id(q) for q in hid}
        aux = [q for q in net.parameters() if id(q) not in hs]
        opt = SingleDeviceMuonWithAuxAdam([dict(params=hid, lr=a.lr, momentum=0.95, weight_decay=a.wd, use_muon=True),
                                           dict(params=aux, lr=a.lr_adam, betas=(0.9, 0.95), eps=1e-10, weight_decay=0.0, use_muon=False)])
    BASE = [g['lr'] for g in opt.param_groups]

# ---------------- twin (2026-10-16): a shadow optimizer of the other kind follows this trajectory; each step both updates are computed
# from the same weights and gradient, only the primary's is applied. Per parameter tensor and step: |d_kronq|, |d_soap|, cos; full
# updates and weights at steps 1-10, every 25 to 1000, every 500 after (in --twin_dir).
DUMP_STEPS = set()
DUMP_KV = set(int(x) for x in a.dump_kv.split(',') if x) if a.dump_kv else set()
def dump_kv(step):                                                    # ANALYSIS (--dump_kv): per-mode gains, v and eigenvalue estimates per tensor
    os.makedirs(a.dump_kv_dir, exist_ok=True); out = {}
    with torch.no_grad():
        for n_, q in net.named_parameters():
            st = opt.state.get(q, {})
            if st.get('Kv') is None: continue
            ev = [torch.diag(o.float().T @ m.float() @ o.float()).cpu() if len(m) else None for m, o in zip(st['GG'], st['Q'])]
            out[n_] = dict(Kv=st['Kv'].float().cpu(), v=st['exp_avg_sq'].float().cpu(), eig=ev)
    torch.save(dict(step=step, state=out), f'{a.dump_kv_dir}/kv_{step}.pt')
if a.dump_dir:
    os.makedirs(a.dump_dir, exist_ok=True)
    DUMP_STEPS = set(range(1, 101)) | set(range(110, 1001, 10)) | set(range(1100, a.steps + 1, a.dump_late))
    print(f'dump: {len(DUMP_STEPS)} steps -> {a.dump_dir}', flush=True)
TWS = None; TS_LOG = []
if a.twin_soap:
    assert a.opt == 'soap' and a.soap_kal and a.dump_dir and a.twin_lr > 0
    from soap import SOAP as _SOAP0                           # the unmodified upstream SOAP
    TS_P = [q for _, q in net.named_parameters()]
    _pe = [net.pos_embed.weight]; _dec = [q for q in dec if q is not net.pos_embed.weight] if 'dec' in dir() else None
    _dec = [q for q in net.parameters() if q.dim() >= 2 and q is not net.pos_embed.weight] if _dec is None else _dec
    _nod = [q for q in net.parameters() if q.dim() < 2]
    TWS = _SOAP0([dict(params=_dec, weight_decay=a.wd), dict(params=_pe, weight_decay=a.wd, max_precond_dim=1, merge_dims=False),
                 dict(params=_nod, weight_decay=0.0)], lr=a.twin_lr, betas=(a.twin_b1, 0.95), precondition_frequency=10, merge_dims=True)
    TS_BASE = [g['lr'] for g in TWS.param_groups]
    assert [len(g['params']) for g in TWS.param_groups] == [len(g['params']) for g in opt.param_groups], 'twin: parameter groups differ from the primary'
    print(f'twin: shadow SOAP (betas {a.twin_b1}, 0.95; lr {a.twin_lr:g}) on the {type(opt).__name__} trajectory', flush=True)
_DUMP_PENDING = {}
def dump_twin(step, dK, dS):
    d = _DUMP_PENDING.pop(step); names = d['names']; P = TS_P
    cpu = lambda x: x.detach().cpu().clone() if torch.is_tensor(x) else x
    d['dK'] = [cpu(x) for x in dK]; d['dS'] = [cpu(x) for x in dS]
    d['shadow_state'] = {names[i]: {k: cpu(v) for k, v in TWS.state[q].items() if k in ('exp_avg', 'exp_avg_sq', 'step')} for i, q in enumerate(P) if q in TWS.state}
    d['shadow_Q'] = {names[i]: [cpu(x) for x in TWS.state[q]['Q']] for i, q in enumerate(P) if q in TWS.state and 'Q' in TWS.state[q] and i < 4}   # a few, to check equality
    torch.save(d, f'{a.dump_dir}/step_{step}.pt')
def dump_state(step, xb, yb, cf, keep=False):
    """ANALYSIS: weights, clipped batch gradient, half-batch gradient (same clip factor) and the optimizer state at this step, before the update."""
    names = [n_ for n_, _ in net.named_parameters()]; P = [q for _, q in net.named_parameters()]
    hb_ = xb.shape[0] // 2
    with torch.enable_grad():
        h1 = torch.autograd.grad(F.mse_loss(net(xb[:hb_]), yb[:hb_]), P, allow_unused=True)
    cpu = lambda x: x.detach().cpu().clone() if torch.is_tensor(x) else ([cpu(y) for y in x] if isinstance(x, (list, tuple)) else ({k: cpu(v) for k, v in x.items()} if isinstance(x, dict) else x))
    with torch.no_grad():
        st = {names[i]: {k: v for k, v in opt.state[q].items()} for i, q in enumerate(P) if q in opt.state}
        d_ = dict(step=step, names=names, W=cpu([q.detach() for q in P]), G=cpu([q.grad for q in P]), H1=cpu([None if g is None else g * cf for g in h1]),
                  clip=cf, lr=[g_['lr'] for g_ in opt.param_groups], opt_state=cpu(st))
    if a.dump_gn and not getattr(dump_state, 'gn_done', False):    # Kronecker-factored Gauss-Newton eigenbases at the first dump
        dump_state.gn_done = True; mods = {n_: m_ for n_, m_ in net.named_modules() if isinstance(m_, torch.nn.Linear) and n_.startswith("blocks.")}
        Xs, Ds, hs = {}, {}, []
        for n_, m_ in mods.items():
            hs.append(m_.register_forward_hook(lambda mod, inp, out, n_=n_: Xs.__setitem__(n_, inp[0].detach().reshape(-1, inp[0].shape[-1]).float())))
            hs.append(m_.register_full_backward_hook(lambda mod, gin, gout, n_=n_: Ds.__setitem__(n_, gout[0].detach().reshape(-1, gout[0].shape[-1]).float())))
        gz_ = torch.Generator(device=xb.device); gz_.manual_seed(4242)
        with torch.enable_grad():
            out_ = net(xb[:hb_]); z_ = torch.randn(out_.shape, device=out_.device, generator=gz_)
            torch.autograd.grad(out_, [q for q in P if q.requires_grad], grad_outputs=z_, allow_unused=True)
        for h_ in hs: h_.remove()
        gn = {}
        for n_ in mods:
            Af = Xs[n_].T @ Xs[n_] / Xs[n_].shape[0]; Sf = Ds[n_].T @ Ds[n_] / Ds[n_].shape[0]
            eA, QA = torch.linalg.eigh(Af.double()); eS, QS = torch.linalg.eigh(Sf.double())
            gn[n_ + '.weight'] = dict(QA=QA.flip(1).float().cpu(), eA=eA.flip(0).float().cpu(), QS=QS.flip(1).float().cpu(), eS=eS.flip(0).float().cpu())
        d_['gn'] = gn
    if keep: _DUMP_PENDING[step] = d_
    else: torch.save(d_, f'{a.dump_dir}/step_{step}.pt')
SH = None
if a.twin:
    assert a.opt in ('kronq', 'soap') and a.twin_lr > 0 and a.twin_dir
    if a.opt == 'kronq':
        from soap import SOAP
        _dec = [q for q in net.parameters() if q.dim() >= 2 and q is not net.pos_embed.weight]; _nod = [q for q in net.parameters() if q.dim() < 2]
        SH = SOAP([dict(params=_dec, weight_decay=a.wd), dict(params=[net.pos_embed.weight], weight_decay=a.wd, max_precond_dim=1, merge_dims=False),
                   dict(params=_nod, weight_decay=0.0)], lr=a.twin_lr, betas=(a.soap_b1, 0.95), precondition_frequency=10, merge_dims=True)
        SH_BASE = [g['lr'] for g in SH.param_groups]
    else:
        _gp2 = torch.Generator(device=DEV); _gp2.manual_seed(a.seed + 1000)
        SH = KronQLM(net, lr=a.twin_lr, lr_adam=a.lr_adam, loss='mse', u_clamp=a.u_clamp, stream=True, weight_decay=a.wd_abs, lam_scale=2.0 / NOUT,
                     stats_rows=a.stats_rows, seed=a.seed, draw_probe=lambda shape: torch.randint(0, 2, shape, device=DEV, generator=_gp2).float() * 2 - 1)
    os.makedirs(a.twin_dir, exist_ok=True)
    TW_NAMES = [n_ for n_, _ in net.named_parameters()]; TW_P = [q for _, q in net.named_parameters()]; TW = []
    TW_DUMP = set(range(1, 101)) | set(range(110, 1001, 10)) | set(range(1100, a.steps + 1, 100))
    TW_KQ = []                                                # per step: both updates in KronQ's basis, by curvature decile per layer
    print(f'twin: shadow {type(SH).__name__} at lr {a.twin_lr:g}; dumps at {len(TW_DUMP)} steps -> {a.twin_dir}', flush=True)

def twin_step(step, loss, out, lr, fac):
    """one step of the primary with the shadow alongside; returns nothing (the primary's update is applied)."""
    kq, sp = (opt, SH) if a.opt == 'kronq' else (SH, opt)
    kq.backward(loss, out)                                    # gradient (+ KronQ's probe statistics) at the current weights
    with torch.no_grad():
        W = [q.detach().clone() for q in TW_P]; G = [q.grad.detach().clone() if q.grad is not None else None for q in TW_P]
        kq.step(a.lr * fac if kq is opt else a.twin_lr * fac)
        dK = [q.detach() - w for q, w in zip(TW_P, W)]; Wk = [q.detach().clone() for q in TW_P]
        for q, w, g in zip(TW_P, W, G): q.copy_(w); q.grad = None if g is None else g.clone()
    if a.grad_clip > 0: torch.nn.utils.clip_grad_norm_(net.parameters(), a.grad_clip)
    base = BASE if sp is opt else SH_BASE
    for g_, b in zip(sp.param_groups, base): g_['lr'] = b * fac
    sp.step()
    with torch.no_grad():
        dS = [q.detach() - w for q, w in zip(TW_P, W)]
        if a.opt == 'kronq':                                  # the primary is KronQ: put its weights back
            for q, w in zip(TW_P, Wk): q.copy_(w)
        TW.append(np.array([[float(x.norm()), float(y.norm()), float((x * y).sum() / (x.norm() * y.norm() + 1e-30))] for x, y in zip(dK, dS)], dtype=np.float32))
        pidx = {id(q): i for i, q in enumerate(TW_P)}; rows = []
        with kronq_lm._fp32():
            for L in kq.layers:                               # [W | b] form of both updates, in KronQ's basis used for this step
                def mat(d):
                    m = d[pidx[id(L.mod.weight)]].float().reshape(L.mod.weight.shape[0], -1)
                    return torch.cat([m, d[pidx[id(L.mod.bias)]].float()[:, None]], 1) if L.has_bias else m
                ck, cs = L.to_basis(mat(dK)), L.to_basis(mat(dS)); lam = (L.S.e[:, None] * L.A.e[None, :]).flatten()
                o = torch.argsort(lam); ck, cs = ck.flatten()[o], cs.flatten()[o]; r = []
                for gk, gs in zip(torch.tensor_split(ck, 10), torch.tensor_split(cs, 10)):
                    r.append([float((gk * gk).sum()), float((gs * gs).sum()), float((gk * gs).sum()), float((torch.sign(gk) == torch.sign(gs)).float().mean())])
                rows.append(r)
        TW_KQ.append(np.array(rows, dtype=np.float32))       # (layers, 10 deciles low..high curvature, [|dK|^2, |dS|^2, <dK,dS>, sign agreement])
        if step in TW_DUMP:
            kst = [dict(name=L.name, SU=L.S.U, SUr=L.S.Ur, Se=L.S.e, AU=L.A.U, AUr=L.A.Ur, Ae=L.A.e, C=L.C, u=L.u, hv=L.hv, period=L.period) for L in kq.layers]
            sst = {TW_NAMES[pidx[id(q)]]: {k: v for k, v in sp.state[q].items()} for g_ in sp.param_groups for q in g_['params'] if q in sp.state}
            cpu = lambda x: x.detach().cpu().clone() if torch.is_tensor(x) else ([cpu(y) for y in x] if isinstance(x, (list, tuple)) else ({k: cpu(v) for k, v in x.items()} if isinstance(x, dict) else x))
            torch.save(dict(step=step, names=TW_NAMES, W=cpu(W), G=cpu(G), dK=cpu(dK), dS=cpu(dS), kronq_state=cpu(kst), soap_state=cpu(sst),
                            kronq_adam=cpu(kq.adam.state_dict()) if kq.adam is not None else None), f'{a.twin_dir}/step_{step}.pt')
        if step % 500 == 0 or step == a.steps:
            np.save(f'{a.twin_dir}/norms_cos.npy', np.stack(TW)); np.save(f'{a.twin_dir}/kronq_basis_deciles.npy', np.stack(TW_KQ))
    for q in TW_P: q.grad = None

@torch.no_grad()
def decay_step(step, fac):
    """TEST decays (2026-10-16), KronQ weights only (not biases), q and k excluded (QK-norm makes them scale-free). Plain: W *= 1 - g fac.
    Selective (every --dec_every steps, rate x dec_every): in KronQ's basis each mode of [W | b] shrinks by g w_k fac, w_k = 1 / (1 +
    lam_k / lam_med) (the layer's median live curvature; dead modes w = 1); the bias column is restored. No state."""
    for L in opt.layers:
        if L.name.endswith('attn.q') or L.name.endswith('attn.k'): continue
        if a.dec_plain > 0: L.mod.weight.mul_(1 - a.dec_plain * fac)
        if a.dec_sel > 0 and step % a.dec_every == 0 and L.S.e is not None and L.A.e is not None:
            lam = L.S.e[:, None] * L.A.e[None, :]; live = lam > 1e-12 * lam.max(); med = lam[live].float().median()
            w = torch.where(live, 1.0 / (1.0 + lam / med), torch.ones_like(lam))
            with kronq_lm._fp32():
                Wm = torch.cat([L.mod.weight.float().reshape(L.mod.weight.shape[0], -1)] + ([L.mod.bias.float()[:, None]] if L.has_bias else []), 1)
                Wn = L.from_basis(L.to_basis(Wm) * (1 - a.dec_sel * a.dec_every * fac * w))
            L.mod.weight.copy_(Wn[:, :L.n_in].reshape(L.mod.weight.shape).to(L.mod.weight.dtype))

@torch.no_grad()
def ceil_u(fr):
    """TEST (not in kronq_lm): ceiling on each mode's log-multiplier, applied after the step (it acts from the next step on), so the
    hypergradient cannot inflate a mode past it. Uniform part c_t from c0 to the clamp; curvature part q_t log(lam / lam_max) with q_t
    fading from --kq_order to 0 (low-curvature modes start with small multipliers and are released gradually)."""
    c = a.kq_ramp_c0 + (a.u_clamp - a.kq_ramp_c0) * fr; q = a.kq_order * (1 - fr); CEIL['n'] = CEIL['hit'] = 0
    for L in opt.layers:
        uf = L.u.float()
        if q > 0 and L.S.e is not None and L.A.e is not None:
            lam = (L.S.e[:, None] * L.A.e[None, :]).clamp_min(0); cl = (c + q * torch.log((lam / lam.max()).clamp_min(1e-30))).clamp(-a.u_clamp, a.u_clamp)
        else: cl = torch.full_like(uf, c)
        CEIL['hit'] += int((uf >= cl - 1e-2).sum()); CEIL['n'] += uf.numel()
        L.u.copy_(torch.minimum(uf, cl).to(L.u.dtype))
CEIL = {'n': 0, 'hit': 0}

@torch.no_grad()
def val_mse():
    return float(sum(F.mse_loss(net(XVA[i:i + 64]), YVA[i:i + 64], reduction='sum') for i in range(0, a.nval, 64)) / (a.nval * NOUT))

# ---------------- checkpoints and rewind
CKPT = {}
if a.ckpt_dir:
    os.makedirs(a.ckpt_dir, exist_ok=True); CKPT = {max(1, int(float(f_) * a.steps)) for f_ in a.ckpt_at.split(',')}
    torch.save({n_: q.detach().cpu() for n_, q in net.named_parameters()}, f'{a.ckpt_dir}/W_0.pt')
START = 1
if a.rewind:
    _d, _s, _al = a.rewind.split(','); _d = os.path.expandvars(_d); _s = int(_s); _al = float(_al); _f = f'{_d}/W_{_s}.pt'
    _t0 = time.time()
    while not (os.path.exists(_f) and os.path.exists(_f + '.ok')):
        if time.time() - _t0 > 7200: raise SystemExit(f'checkpoint {_f} did not appear')
        time.sleep(20)
    W0_ = torch.load(f'{_d}/W_0.pt'); WS_ = torch.load(_f)
    with torch.no_grad():
        for n_, q in net.named_parameters(): q.copy_((W0_[n_] + _al * (WS_[n_] - W0_[n_])).to(q.device, q.dtype))
    START = _s + 1
    if a.opt == 'kronq': opt.t = _s
    print(f'rewound to W0 + {_al} (W_{_s} - W0), continuing from step {START}', flush=True)

# ---------------- full-state checkpoints and exact resume (2026-10-17)
SAVE = {int(x) for x in a.save_state.split(',') if x} if a.save_state else set()
if SAVE: assert a.state_dir and WORLD == 1 and a.opt == 'soap', '--save_state: single-GPU SOAP runs'; os.makedirs(a.state_dir, exist_ok=True)
def save_state(step):
    torch.save(dict(step=step, net=net.state_dict(), opt=opt.state_dict(), calls=_calls[0], slot=_slot[0], gs=_gs.get_state(),
                    cpu_rng=torch.get_rng_state(), cuda_rng=torch.cuda.get_rng_state(), args=vars(a)), f'{a.state_dir}/state_{step}.pt.tmp')
    os.replace(f'{a.state_dir}/state_{step}.pt.tmp', f'{a.state_dir}/state_{step}.pt')
if a.resume:
    assert (WORLD == 1 or a.polys) and a.opt == 'soap', '--resume: single-GPU SOAP runs (or --polys, data parallel)'
    _st = _RES
    net.load_state_dict(_st['net']); opt.load_state_dict(_st['opt'])
    for _g, _b in zip(opt.param_groups, BASE): _g['lr'] = _b               # restored to the base lr; the loop sets lr x fac each step
    assert _slot[0] == _st['slot'] and _calls[0] == _st['calls'], 'data stream position mismatch'
    torch.set_rng_state(_st['cpu_rng'].cpu()); torch.cuda.set_rng_state(_st['cuda_rng'].cpu())
    START = _st['step'] + 1; del _st, _RES
    print(f'resumed full state from {a.resume}: continuing at step {START}', flush=True)
if a.dump_dir and a.dump_dense: DUMP_STEPS |= set(range(START, START + a.dump_dense))
OSC = None
POLY = None
if a.poly:                                                     # TEST: the polynomial Gauss-Newton step (poly_step.py) instead of SOAP's
    assert a.opt == 'soap' and WORLD == 1, '--poly: single GPU, with --opt soap (its state only as the analysis basis)'
    from poly_step import PolyStep
    POLY = PolyStep(net, a, emit)
ECAP = None
if a.edge_cap > 0:                                             # TEST: momentum gains capped by the measured edge (edge_cap.py)
    assert a.opt == 'soap' and a.soap_kal and WORLD == 1, '--edge_cap: single-GPU SOAP + Kalman'
    from edge_cap import EdgeCap
    ECAP = EdgeCap(net, opt, emit, margin=a.edge_cap, R=a.edge_R, start=2 * a.warmup, weighted=bool(a.edge_cap_w))
LIFT = None
if a.lift_every > 0:                                           # TEST: first-order lift kick every --lift_every steps (lift_kick.py)
    assert a.opt == 'soap' and WORLD == 1, '--lift_every: single-GPU SOAP-family runs'
    from lift_kick import LiftKick
    LIFT = LiftKick(net, opt, emit, every=a.lift_every, eta=a.lift_eta, filt=bool(a.lift_filt), cb=a.lift_cb, start=2 * a.warmup)
FG = None
if a.fgamma_every > 0:                                         # TEST: the held-rough-error drive (fgamma_drive.py; RKHS_FIBER.md 10.2)
    assert a.opt == 'soap' and WORLD == 1, '--fgamma_every: single-GPU SOAP-family runs'
    from fgamma_drive import FGammaDrive
    _pg = torch.Generator(); _pg.manual_seed(3000 + a.seed)       # probe pairs from the live buffer, OWN generator: the data stream and the
    def probe_draw(m):                                            # training batches are untouched (mu = 0 reproduces the plain run exactly)
        idx = torch.randint(0, a.buffer * CH, (m,), generator=_pg); return XB[idx][:, None], YB[idx][:, None]
    FG = FGammaDrive(net, emit, probe_draw, every=a.fgamma_every, mu=a.fgamma_mu, beta=a.fgamma_beta, gamma_rel=a.fgamma_gamma, nb=a.fgamma_nb, ms=a.fgamma_ms, start=(a.fgamma_start or START), mode=a.fgamma_mode, check=a.fgamma_check, filt=a.fgamma_filt, tdrive=a.fgamma_t, part=a.fgamma_part, score_every=a.fgamma_score_every, score_nb=a.fgamma_score_nb, apply=a.fgamma_apply)
POLYS = None
if a.polys:                                                    # TEST: exact top + polynomial in the preconditioned kernel (polys_opt.py)
    assert a.opt == 'soap' and a.resume, '--polys: from a SOAP --resume (its state supplies the basis)'
    from polys_opt import PolySStep
    _pr = np.random.default_rng(4244); _xh = []
    for _c, _o in zip(_pr.choice(starts, 32), _pr.integers(0, CH, 32)):
        _xh.append((torch.from_numpy(np.asarray(_OM[int(_c) + int(_o)], dtype=np.float32)) - TM) / TS)
    POLYS = PolySStep(net, opt, a, emit, torch.stack(_xh)[:, None].to(DEV))
HYB = None
if a.hyb_basis:                                                # TEST: exact top modes, SOAP for the rest (hybrid_top.py)
    assert a.opt == 'soap' and WORLD == 1 and not a.poly, '--hyb_basis: single-GPU plain SOAP'
    from hybrid_top import HybridTop
    HYB = HybridTop(net, a.hyb_basis, a.hyb_thmin, a.hyb_c, emit, log=int(os.environ.get('HYB_LOG', 50)), deflate=a.hyb_deflate, diag=int(os.environ.get('HYB_DIAG', 0)), aware=a.hyb_aware, cb=int(os.environ.get('HYB_CB', 128)), refresh=a.hyb_refresh, rcb=int(os.environ.get('HYB_RCB', 32)), mult=a.hyb_mult, rho=a.hyb_rho, gcb=int(os.environ.get('HYB_GCB', 16)))
RESP = None
if a.resp_dir:                                                 # ANALYSIS: per-mode response a_k of the run's own steps (osc_probe.RespProbe)
    assert a.resume and a.opt == 'soap' and WORLD == 1, '--resp_dir: single-GPU SOAP-family runs from --resume'
    from osc_probe import RespProbe
    os.makedirs(a.resp_dir, exist_ok=True); _pr = np.random.default_rng(4243); _xh = []
    for _c, _o in zip(_pr.choice(starts, 64), _pr.integers(0, CH, 64)):
        _xh.append((torch.from_numpy(np.asarray(_OM[int(_c) + int(_o)], dtype=np.float32)) - TM) / TS)
    RESP = RespProbe(net, opt, a, torch.stack(_xh)[:, None].to(DEV), nm=a.resp_nm, seed=a.seed); RESP.start(a.lr, a.steps - START + 1)
RING = None
if a.ring_dir:                                                 # ANALYSIS: F12's ring test with the run's own optimizer (osc_probe.RingProbe)
    assert a.resume and a.opt == 'soap' and WORLD == 1, '--ring_dir: single-GPU SOAP-family runs from --resume'
    from osc_probe import RingProbe
    os.makedirs(a.ring_dir, exist_ok=True); _pr = np.random.default_rng(4243); _xh = []
    for _c, _o in zip(_pr.choice(starts, 64), _pr.integers(0, CH, 64)):
        _xh.append((torch.from_numpy(np.asarray(_OM[int(_c) + int(_o)], dtype=np.float32)) - TM) / TS)
    RING = RingProbe(net, opt, a, torch.stack(_xh)[:, None].to(DEV), drop=int(os.environ.get('RING_DROP', 50)), maxlag=int(os.environ.get('RING_MAXLAG', 400))); RING.start(a.lr, a.steps - START + 1)
if a.osc_dir:                                                  # ANALYSIS: oscillation per mode (osc_probe.py); reads state, extra probe gradients only
    assert a.resume and a.opt == 'soap' and WORLD == 1, '--osc_dir: single-GPU SOAP-family runs from --resume'
    from osc_probe import OscProbe
    os.makedirs(a.osc_dir, exist_ok=True); a.osc_T = a.steps - START + 1
    _pr = np.random.default_rng(4242); _xp, _yp = [], []                 # fixed probe batch: 128 random training pairs, the same for every run
    for _c, _o in zip(_pr.choice(starts, 128), _pr.integers(0, CH, 128)):
        _f = (torch.from_numpy(np.asarray(_OM[int(_c) + int(_o):int(_c) + int(_o) + TL + 1:TL], dtype=np.float32)) - TM) / TS
        _xp.append(_f[0]); _yp.append((_f[1] - _f[0]) / YSC)
    OSC = OscProbe(net, opt, a, torch.stack(_xp)[:, None].to(DEV), torch.stack(_yp)[:, None].to(DEV)); OSC.start(START - 1, a.lr); OSC_CF = []

# ---------------- training
EMA_H = [int(x) for x in a.ema_half.split(',') if x]
EMA = {h_: [q.detach().float().clone() for q in net.parameters()] for h_ in EMA_H}   # started at the (resumed) weights
tw = 0.0
for step in range(START, a.steps + 1):
    _p = (step - 1) / a.steps                                   # learning-rate schedule after warmup (--sched)
    if a.sched == 'cosine': _d = a.lr_min + (1 - a.lr_min) * 0.5 * (1 + math.cos(math.pi * _p))
    elif a.sched == 'wsd' and a.decay_start != 0:            # explicit decay start / length (-1: stable only)
        _x = 0.0 if (a.decay_start < 0 or step <= a.decay_start) else min(1.0, (step - a.decay_start) / max(a.decay_len, 1))
        _sh = {'linear': _x, 'sqrt': math.sqrt(_x), 'cos': 0.5 * (1 - math.cos(math.pi * _x))}[a.decay_shape]   # fraction of the way down
        _d = 1 - (1 - a.lr_min) * _sh
    elif a.sched == 'wsd': _d = 1.0 if _p < 1 - a.decay_frac else 1 - (1 - a.lr_min) * (_p - (1 - a.decay_frac)) / a.decay_frac
    else: _d = (1 - _p) ** a.lr_pow
    fac = (min(1.0, step / a.warmup) if a.warmup else 1.0) * _d; lr = a.lr * fac
    xb, yb = draw(a.batch); torch.cuda.synchronize(); t0 = time.time()
    SPLIT = a.opt == 'kronq' and a.kq_step == 'pm' and a.pm_bulk == 'gn_noise' and SH is None
    if SPLIT:                                                 # two half-batch gradients; their difference gives the within-step noise
        hb_ = xb.shape[0] // 2
        with opt.capture(True): out = net(xb[:hb_])
        l1 = F.mse_loss(out, yb[:hb_]) / 2; opt.backward(l1, out)
        opt.half = [torch.cat([L.mod.weight.grad.float().reshape(L.mod.weight.shape[0], -1)] + ([L.mod.bias.grad.float()[:, None]] if L.has_bias else []), 1) for L in opt.layers]
        with opt.capture(False): out2 = net(xb[hb_:])
        l2 = F.mse_loss(out2, yb[hb_:]) / 2; loss = (l1 + l2).detach()
    else:
        if a.opt == 'kronq' and (a.kal_transport or a.kq_swap):    # explicit capture (the transport's second forward must not record)
            with opt.capture(not a.kq_swap): out = net(xb)
        elif (a.opt == 'soap' and (a.soap_kal_permode in (2, 3) or a.pm5 == 2)) or a.poly or a.polys: out = None   # forward in the branch below # forward and backward in two halves below
        else: out = net(xb)
        loss = F.mse_loss(out, yb) if out is not None else None
        if WORLD > 1 and loss is not None: loss = loss / WORLD   # local mean x (local / global batch): per-row gradients as on one GPU
    if a.kq_null and a.opt == 'kronq':
        QK = [m_ for n_, m_ in net.named_modules() if n_.endswith('attn.q') or n_.endswith('attn.k')]; HD = a.head_dim
        QK0 = [(m_.weight.detach().clone(), m_.bias.detach().clone()) for m_ in QK]
    upd_now = a.log_upd and step % a.log_upd == 0
    if upd_now: W0 = {n_: q.detach().clone() for n_, q in net.named_parameters()}
    if SH is not None: twin_step(step, loss, out, lr, fac)
    elif a.opt == 'kronq' and SPLIT:
        opt.backward(l2); (MLOG.step(lr) if MLOG else opt.step(lr)); opt.zero_grad(); opt.half = None
    elif a.opt == 'kronq':
        if a.decay != 'tied':
            on = step <= a.decay_cut * a.steps
            opt.h['weight_decay'] = 0.0 if not on else (a.wd_abs if a.decay == 'cut' else a.wd_abs / max(fac, 1e-12))   # step() multiplies by fac
        opt.backward(loss, out)
        if WORLD > 1:                                         # sum over ranks = the global-batch gradient
            gl = [q.grad for q in net.parameters() if q.grad is not None]; flat = torch.cat([g.reshape(-1) for g in gl])
            if a.kq_kalman == 'order2':                       # split-half difference (even minus odd ranks): the batch noise of the gradient
                dif = flat * (1.0 if RANK % 2 == 0 else -1.0); dist.all_reduce(dif)
            dist.all_reduce(flat)
            o_ = 0
            for g in gl: g.copy_(flat[o_:o_ + g.numel()].view_as(g)); o_ += g.numel()
            dist.all_reduce(loss.detach()); loss = loss.detach()
            if a.kq_kalman == 'order2':                       # per KronQ layer, in [W | b] form (the optimizer rotates it into its basis)
                pos, o_ = {}, 0
                for q in gl: pos[id(q)] = o_; o_ += q.numel()
                def _d(q): return dif[pos[id(q)]:pos[id(q)] + q.numel()].view_as(q)
                opt.gdiff = [torch.cat([_d(L.mod.weight.grad).float().reshape(L.mod.weight.shape[0], -1)] + ([_d(L.mod.bias.grad).float()[:, None]] if L.has_bias else []), 1)
                             for L in opt.layers]
        if a.kq_swap:                                         # TEST: SOAP's statistics, factors G G^T and G^T G of the batch gradient
            with torch.no_grad(), kronq_lm._fp32():
                for L in opt.layers:
                    Gm = L.grad(); L.nS = kronq_lm._batch_factor(L.S, Gm.T.contiguous()); L.nA = kronq_lm._batch_factor(L.A, Gm)
        TR = a.kal_transport and step > a.kal_start                   # early training: no transport
        if TR: GOLD = [L.grad().clone() for L in opt.layers]
        (MLOG.step(lr) if MLOG else opt.step(lr)); opt.zero_grad()
        if TR:                                                # TEST: carry the momentum to the new weights with the exact same-batch change
            with opt.capture(False): out2 = net(xb)
            l2 = F.mse_loss(out2, yb) / WORLD; l2.backward()
            if WORLD > 1:
                gl2 = [q.grad for q in net.parameters() if q.grad is not None]; fl2 = torch.cat([g.reshape(-1) for g in gl2]); dist.all_reduce(fl2)
                o_ = 0
                for g in gl2: g.copy_(fl2[o_:o_ + g.numel()].view_as(g)); o_ += g.numel()
            with torch.no_grad(), kronq_lm._fp32():
                rat = []
                for l, L in enumerate(opt.layers):
                    T = (1 - opt._kprod[l]) * L.to_basis(L.grad() - GOLD[l])
                    if step % a.eval_every == 0: rat.append(float(T.norm() / (L.C.float().norm() + 1e-30)))
                    L.C.copy_((L.C.float() + T).to(L.C.dtype))
                if rat: emit('transport_ratio', [float(np.quantile(rat, q_)) for q_ in (0.1, 0.5, 0.9)], step)
            del GOLD; opt.zero_grad()
        if MLOG and step % 50 == 0: MLOG.flush()
        if a.dec_plain > 0 or a.dec_sel > 0: decay_step(step, fac)
        if a.kq_ramp > 0 and step < a.kq_ramp * a.steps: ceil_u(step / (a.kq_ramp * a.steps))
        if a.kq_ushrink > 0:
            for L in opt.layers: L.u.mul_(2.0 ** (-1.0 / a.kq_ushrink))
        if a.kq_ureset > 0 and step % a.kq_ureset == 0:
            for L in opt.layers: L.u.zero_()
        if a.kq_ceil_late > 0 and step > a.kq_ceil_late * a.steps:
            _c = a.u_clamp * (1 - (step / a.steps - a.kq_ceil_late) / (1 - a.kq_ceil_late))
            for L in opt.layers: L.u.clamp_(max=_c)
    elif a.opt == 'soap' and (a.soap_kal_permode in (2, 3) or a.pm5 == 2):    # SOAP + model-based per-mode Kalman gain: split-half backward
        assert WORLD == 1, 'soap_kal_permode 2: single GPU (the split-half noise is taken from two half-batch backwards)'
        opt.zero_grad(set_to_none=True); hb_ = xb.shape[0] // 2
        l1 = F.mse_loss(net(xb[:hb_]), yb[:hb_]) / 2; l1.backward()
        G1 = {id(q): q.grad.detach().clone() for q in net.parameters() if q.grad is not None}
        l2 = F.mse_loss(net(xb[hb_:]), yb[hb_:]) / 2; l2.backward(); loss = (l1 + l2).detach()
        if a.grad_clip > 0:                                   # the half gradient gets the same clip factor as the full one
            tn = torch.nn.utils.clip_grad_norm_(net.parameters(), a.grad_clip); cf = (a.grad_clip / (tn + 1e-6)).clamp(max=1.0)
            for k_ in G1: G1[k_].mul_(cf)
        opt.g1 = G1
        for g, b in zip(opt.param_groups, BASE): g['lr'] = b * fac
        opt.step(); opt.g1 = None
    elif POLYS is not None:                                   # TEST: exact top + polynomial in the preconditioned kernel (no SOAP step)
        _xc = torch.cat([draw(a.batch)[0] for _ in range(max(0, -(-a.polys_cb // a.batch) - 1))]) if a.polys_cb > a.batch else None   # extra pairs for the curvature
        loss = POLYS.step(xb, yb, _xc); cf_ = 1.0
    elif POLY is not None:                                    # TEST: polynomial Gauss-Newton step (no SOAP step, no clipping)
        loss = POLY.step(xb, yb, [draw(a.batch) for _ in range(max(0, a.poly_gb // a.batch - 1))]); cf_ = 1.0
    else:
        opt.zero_grad(set_to_none=True); loss.backward()
        cf_ = 1.0
        if a.grad_clip > 0:
            tn_ = torch.nn.utils.clip_grad_norm_(net.parameters(), a.grad_clip); cf_ = float((a.grad_clip / (tn_ + 1e-6)).clamp(max=1.0))
        if TWS is not None:                                    # twin: the shadow SOAP steps first from the same weights and gradient
            with torch.no_grad(): Wt_ = [q.detach().clone() for q in TS_P]
            for g, b in zip(TWS.param_groups, TS_BASE): g['lr'] = b * fac
            TWS.step()
            with torch.no_grad():
                dS_ = [q.detach() - w for q, w in zip(TS_P, Wt_)]
                for q, w in zip(TS_P, Wt_): q.copy_(w)
        if a.dump_dir and a.opt == 'soap' and step in DUMP_STEPS and TWS is None: dump_state(step, xb, yb, cf_)
        if TWS is not None and step in DUMP_STEPS: dump_state(step, xb, yb, cf_, keep=True)
        for g, b in zip(opt.param_groups, BASE): g['lr'] = b * fac
        if FG is not None: FG.before(step)
        if HYB is not None: HYB.before(cf_, xb)
        opt.step()
        if HYB is not None: HYB.after(step)
        if FG is not None: FG.after(step)
        if ECAP is not None: ECAP.after_step(xb, step)
        if LIFT is not None: LIFT.after_step(xb, yb, step)
        if DUMP_KV and step in DUMP_KV: dump_kv(step)
        if a.refresh_eps > 0 and (step % 500 == 0 or step == a.steps):
            _rn = type(opt).REFRESH_N; emit('refresh', dict(refreshes=_rn[0], checks=_rn[1], share=_rn[0] / max(_rn[1], 1)), step)
        if TWS is not None:
            with torch.no_grad():
                dK_ = [q.detach() - w for q, w in zip(TS_P, Wt_)]
                TS_LOG.append(np.array([[float(x.norm()), float(y.norm()), float((x * y).sum() / (x.norm() * y.norm() + 1e-30))] for x, y in zip(dK_, dS_)], dtype=np.float32))
                if step in DUMP_STEPS: dump_twin(step, dK_, dS_)
                if step % 500 == 0 or step == a.steps: np.save(f'{a.dump_dir}/twin_cos.npy', np.stack(TS_LOG))
    if a.kq_null and a.opt == 'kronq':
        with torch.no_grad():                                 # per head: remove the step's component along the head's own rows of [W | b]
            for m_, (w0, b0) in zip(QK, QK0):
                W0m = torch.cat([w0, b0[:, None]], 1).reshape(-1, HD, w0.shape[1] + 1); dW = torch.cat([m_.weight - w0, (m_.bias - b0)[:, None]], 1).reshape(-1, HD, w0.shape[1] + 1)
                coef = (dW * W0m).sum((1, 2), keepdim=True) / (W0m * W0m).sum((1, 2), keepdim=True).clamp_min(1e-30); dW = (dW - coef * W0m).reshape(w0.shape[0], -1)
                m_.weight.copy_(w0 + dW[:, :-1]); m_.bias.copy_(b0 + dW[:, -1])
    torch.cuda.synchronize(); tw += time.time() - t0
    if RESP is not None:
        RESP.after_step(xb, yb, cf_, loss.detach())
        if step == a.steps: RESP.finish(f'{a.resp_dir}/resp_s{a.seed}.pt')
    if RING is not None:
        RING.after_step()
        if step == a.steps: RING.finish(f'{a.ring_dir}/ring_s{a.seed}.json', f'{a.opt} {"per-mode Kalman" if a.soap_kal_permode == 4 else "per-tensor Kalman" if a.soap_kal else "b1=" + str(a.soap_b1)} lr {a.lr:g} seed {a.seed}')
    if OSC is not None:
        OSC.after_step(step, lr, loss.detach(), cf_); OSC_CF.append(cf_)
        if step == a.steps: OSC.finish(f'{a.osc_dir}/osc.pt', a.lr, float(np.median(OSC_CF)))
    if EMA_H:                                                 # ANALYSIS: exponential moving averages of the weights (--ema_half)
        with torch.no_grad():
            for h_, E_ in EMA.items():
                b_ = 0.5 ** (1.0 / h_)
                for e_, q_ in zip(E_, net.parameters()): e_.mul_(b_).add_(q_.detach().float(), alpha=1 - b_)
    if upd_now:
        with torch.no_grad(): emit('rel_upd', {n_: float((q - W0[n_]).norm() / (W0[n_].norm() + 1e-30)) for n_, q in net.named_parameters()}, step)
        del W0
    if step % 50 == 0: emit('train_batch_loss', float(loss.detach()), step)
    if step in SAVE: save_state(step)
    if step in CKPT:
        torch.save({n_: q.detach().cpu() for n_, q in net.named_parameters()}, f'{a.ckpt_dir}/W_{step}.pt'); open(f'{a.ckpt_dir}/W_{step}.pt.ok', 'w').close()
    if step % a.eval_every == 0 or step == a.steps:
        v = val_mse(); emit('val', v, step); emit('train_wall', tw, step)
        if EMA_H:                                             # val of each weight EMA (weights swapped in, then restored)
            with torch.no_grad():
                keep = [q.detach().clone() for q in net.parameters()]
                for h_, E_ in EMA.items():
                    for e_, q_ in zip(E_, net.parameters()): q_.copy_(e_.to(q_.dtype))
                    emit(f'val_ema{h_}', val_mse(), step)
                for k_, q_ in zip(keep, net.parameters()): q_.copy_(k_)
                del keep
        if WORLD > 1:                                         # the replicas must stay identical: log the spread of a weight checksum
            cs_ = torch.tensor([float(sum(q.double().abs().sum() for q in net.parameters()))], device=DEV, dtype=torch.float64)
            hi_, lo_ = cs_.clone(), cs_.clone(); dist.all_reduce(hi_, dist.ReduceOp.MAX); dist.all_reduce(lo_, dist.ReduceOp.MIN)
            emit('replica_spread', float((hi_ - lo_) / cs_), step)
        if KAL['mode'] in ('adapt', 'fixed') and a.opt == 'kronq' and hasattr(opt, '_kg'): emit('kalman_gain', [round(x, 4) for x in opt._kg], step)
        if KAL['mode'] == 'order2': emit('kal2_groups', opt.log_groups(), step)
        def _rho_rep(st):                                     # --pm4_split: persistence of the per-mode statistics between evaluations
            r_ = (st['av'] / st['bv']).flatten().float(); prev = st.get('rho_snap'); st['rho_snap'] = (st['av'] / st['bv']).clone()
            lv2_ = torch.log(st['exp_avg_sq'].float().clamp_min(1e-30)); lvp = st.get('lv_snap'); st['lv_snap'] = lv2_.clone(); lv_ = lv2_.flatten()
            out = dict(rho_sd=round(float(r_.std()), 4), rho_mean=round(float(r_.mean()), 4))
            cc = lambda x, y: round(float(torch.corrcoef(torch.stack([x, y]))[0, 1]), 4)
            if prev is not None:
                lk_ = torch.log(st['Kv'].float()).flatten()
                out['rep'] = cc(r_, prev.flatten().float())                    # does a mode keep its lag statistic?
                out['k_drho'] = cc(lk_, (r_ - prev.flatten().float()).abs())   # do low-gain modes change less? (> 0 if so)
                if lvp is not None: out['k_dlv'] = cc(lk_, (lv_ - lvp.flatten()).abs())  # same, for the second moment
            return out
        if a.opt == 'soap' and a.soap_kal:                    # per-tensor gains, and the spread of the per-mode deviations (std of delta)
            _st = [st for st in opt.state.values() if 'K' in st]
            emit('soap_kal', dict(K=[round(float(st['K']), 4) for st in _st],
                                  delta_std=[round(float(st['delta'].std()), 4) for st in _st if st.get('delta') is not None],
                                  pm2=[dict(H=round(float(1 / (1 - st['bH'])), 1), s=round(float(st['pm_s']), 4), ratio_mean_log=round(float((st['Km'] / st['K'].clamp_min(1e-12)).log().mean()), 4),
                                            ratio_med=round(float((st['Km'] / st['K'].clamp_min(1e-12)).median()), 4),
                                            frac_off=round(float(((st['Km'] / st['K'].clamp_min(1e-12)).log().abs() > 0.1).float().mean()), 4))
                                       for st in _st if st.get('c0') is not None],
                                  pm3=[dict(s=round(float(st['pm_s']), 4), ratio_mean_log=round(float((st['Km'] / st['K'].clamp_min(1e-12)).log().mean()), 4),
                                            ratio_med=round(float((st['Km'] / st['K'].clamp_min(1e-12)).median()), 4),
                                            frac_off=round(float(((st['Km'] / st['K'].clamp_min(1e-12)).log().abs() > 0.1).float().mean()), 4))
                                       for st in _st if st.get('Le') is not None],
                                  stiff=[dict(q=[round(float(x), 3) for x in torch.quantile(torch.log10(st['Km_st'] / st['K']).flatten().float()[:2**24], torch.tensor([0.1, 0.5, 0.9], device=st['K'].device))],
                                              at_min=round(float((st['Km_st'] <= a.kal_stiff_kmin * 1.0001).float().mean()), 4), at_1=round(float((st['Km_st'] >= 0.9999).float().mean()), 4),
                                              lv=[round(float(x), 2) for x in torch.quantile(torch.log10(st['exp_avg_sq'].clamp_min(1e-30)).flatten().float()[:2**24], torch.tensor([0.1, 0.5, 0.9], device=st['K'].device))])
                                         for st in _st if st.get('Km_st') is not None],
                                  v_cmp=[[round(x, 4) for x in st['v_cmp']] for st in _st if st.get('v_cmp') is not None],
                                  Kv2=[round(float(st['Kv2']), 5) for st in _st if st.get('Kv2') is not None],
                                  pm5=[[round(x, 5) for x in st['K5_stat']] for st in _st if st.get('K5_stat') is not None],
                                  kfd=[dict(KU=[round(float(x), 4) for x in st['KU']], K_T=round(float(st['K']), 4)) for st in _st if st.get('KU') is not None],
                                  pm4=[dict(q=[round(float(x), 3) for x in torch.quantile(torch.log10(st['Kv'].flatten().float()[:2**24]), torch.tensor([0.1, 0.5, 0.9], device=st['Kv'].device))],
                                            at_floor=round(float((st['Kv'] <= a.kal_kmin * 1.0001).float().mean()), 4), K_T=round(float(st['K']), 4),
                                            corr_lv=round(float(torch.corrcoef(torch.stack([torch.log(st['Kv'][st['exp_avg_sq'] > 0]), torch.log(st['exp_avg_sq'][st['exp_avg_sq'] > 0])]))[0, 1]), 4),
                                            **(_rho_rep(st) if a.pm4_split else {}))
                                       for st in _st if st.get('Kv') is not None]), step)
        if a.opt == 'kronq' and step % (5 * a.eval_every) == 0: emit('u_stats', opt.u_stats(), step)
        if a.opt == 'kronq' and a.kq_ramp > 0 and CEIL['n']: emit('at_ceiling', CEIL['hit'] / CEIL['n'], step)
        print(f'step {step} val {v:.5g} train_batch {float(loss.detach()):.5g} wall {time.time() - T0:.0f}s', flush=True)
        if not math.isfinite(v): emit('diverged', 1, step); break

if a.opt == 'kronq' and MLOG: MLOG.flush(final=True)
vals = [r['value'] for r in rows if r['metric'] == 'val']
emit('val_final', vals[-1], a.steps); emit('val_best', min(v for v in vals if math.isfinite(v)) if any(map(math.isfinite, vals)) else math.nan, a.steps)
if a.rollout > 0 and math.isfinite(vals[-1]):
    with torch.no_grad():
        span = TL * a.rollout; st0 = torch.linspace(0, XVA.shape[0] - 1 - span, a.rollout_starts, device=DEV).long()
        xr = XVA[st0].clone(); var0 = float(XVA.var())
        for k in range(1, a.rollout + 1):
            xr = xr + YSC * torch.cat([net(xr[i:i + 64]) for i in range(0, xr.shape[0], 64)]); xt = XVA[st0 + TL * k]   # chunked: 256 starts
            emit('roll_nmse', float(((xr - xt) ** 2).mean()) / var0, k)
    print('rollout nmse ' + ' '.join(f"h{r['step']}:{r['value']:.3g}" for r in rows if r['metric'] == 'roll_nmse' and r['step'] in (1, 2, 5, 10, 20, 50)), flush=True)
if a.save_final and RANK == 0:                                      # final weights for post-hoc measurements (fast residual energy, Jacobian checks)
    fpath = f'{a.state_dir}/state_final.pt' if a.state_dir else os.path.splitext(a.out)[0] + '_final.pt'
    os.makedirs(os.path.dirname(fpath) or '.', exist_ok=True)
    fin = dict(step=step, net=net.state_dict(), args=vars(a), git=GIT)
    try: fin['opt'] = opt.state_dict()
    except Exception as e_: fin['opt_error'] = repr(e_)
    torch.save(fin, fpath + '.tmp'); os.replace(fpath + '.tmp', fpath); emit('final_state', fpath, a.steps); print(f'final state saved to {fpath}', flush=True)
emit('h5_stream', dict(chunks=STAT['chunks'], passes=STAT['chunks'] * CH / NTR, wait_s=round(STAT['wait'], 1)), a.steps)
emit('wall', dict(total=time.time() - T0, train=tw, s_per_step=tw / max(1, step - START + 1)), a.steps)   # steps run (was: absolute step, wrong after --resume)
emit('peak_gib', torch.cuda.max_memory_allocated() / 2**30, a.steps)
emit('world', WORLD, a.steps)
if RANK == 0:
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, 'w') as fh:
        for r in rows: fh.write(json.dumps(r) + '\n')
print(f'{a.opt} swin E{E} D{D}: val {vals[-1]:.5g} train {tw:.0f}s ({tw / max(1, step):.3f} s/step) peak {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB wall {time.time() - T0:.0f}s', flush=True)
if WORLD > 1: dist.barrier(); dist.destroy_process_group()
