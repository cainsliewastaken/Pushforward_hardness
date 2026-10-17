"""TEST COPY of swin_study.py (2026-10-16, decay/mechanism chat) with weight checkpoints and the REWIND test for early commitment:
  --ckpt_dir D --ckpt_at 0.1,0.2,0.3   save the initial parameters (step 0) and the parameters at those fractions of the run
  --rewind D,STEP,ALPHA               start from W0 + ALPHA (W_STEP - W0) (every parameter, gains included; fresh optimizer state) and
                                      train steps STEP+1 .. --steps on the same schedule; waits for the checkpoint to appear
Diagnosis of the late-training floor (2026-10-16):
  --kq_step adam        KronQ's basis and statistics, but the step in the basis is Adam's m_hat / (sqrt(v_hat) + eps) (b1 0.9, --adam_b2);
                        the second moment is kept in KronQLM's per-mode multiplier slot (moved between bases by squared overlaps)
  --dec_qk G            TEST: selective decay on q, k too, with each head's radial part removed (direction changes, norm does not)
  --dec_plain G / --dec_sel G   TEST decays on KronQ weights except q, k: plain decoupled, or curvature-selective in KronQ's basis
                        (mode rate G / (1 + lam / lam_med), applied every --dec_every steps); both follow the lr schedule
  --kq_step kal         Kalman-filtered momentum without host syncs (class KronQKal), with --reg_r exploration; --kal_groups 1: two gains
                        (rough / stiff) interpolated by the curvature weight; --kal_pred 1: the filter predicts the gradient change of its
                        own last step from KronQ's curvature, with the scale learned online
  --kq_step fused       one per-mode operator: (|m_hat| / sqrt(v_hat) + --f_r w) sign(m), with per-mode momentum horizon from
                        --f_nr (rough) to --f_ns (stiff) steps along the same smooth curvature weight w (class KronQFused)
  --reg_mode agg        exploration along the momentum re-weighted toward low curvature, w * m (no per-mode sign), instead of w * sign(m)
  --kq_step reg         Adam's step in KronQ's basis plus a sign step weighted continuously toward low-curvature modes,
                        w = 1 / (1 + (lam / lam_med)^p), scaled to --reg_r times the Adam step per layer (class KronQReg)
  --kq_probe emp        output-side factor from the real loss gradient (residual-weighted, as SOAP's) instead of the random-sign probe
  --kq_step pm          per-mode KronQ, no multipliers (class KronQPM): stiff top --pm_stiff of modes get a long-horizon Adam step;
                        the bulk gets --pm_bulk sign | gn | gn_noise (only curvature ranks and ratios are used, no absolute scale)
  --qk_sphere C         per head of q and k: radial part of the step removed and the head rows held at C x their initial norm
                        (gradient descent on the sphere; the lr schedule sets the angle per step; no decay on q, k)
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
SOAP + Kalman (2026-10-16): --soap_kalman 1 (adaptive Kalman momentum as swin_kalman.py: --kal_k0, --kal_eta, --kal_kmin), combinable with --soap_block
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
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            lam = Se[:, None] * Ae[None, :] * lam_scale; live = lam > reltol * lam.max()
            C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); gf = g.float()
            v = u.float().mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); u.copy_(v.to(u.dtype))
            t = max(self.t, 1); D = (C.float() / (1 - b1 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)
            return torch.where(live, D, torch.zeros_like(D))
        self._upd = upd
        for L in self.layers: L.u.zero_()

    def _push(self, L, g):
        t = max(self.t, 1); v = L.u.float(); return (L.C.float() / (1 - 0.9 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)

    def step(self, lr=None):
        with swapped(kronq_lm, self._upd): super().step(lr)

class KronQKal(KronQLM):
    """Kalman-filtered momentum in KronQ's basis, without host syncs (TEST, 2026-10-16; --kq_step kal). Adam's step m_hat / sqrt(v_hat)
    (v in L.u) plus the sign exploration r (||D|| / ||E||) w sign(C) of --kq_step reg; the momentum C is a Kalman estimate of each mode's
    gradient. All filter scalars stay on the GPU (no float() reads).
      single gain (--kal_groups 0): C <- C + K (g - C), K per layer adapted to whiten the innovations, K <- clamp(K exp(eta a / b),
        kmin, 1), a, b smoothed <e_t, e_t-1>, <e_t, e_t> (as swin_kalman.py --kq_kalman adapt);
      two smooth gains (--kal_groups 1): K_k = w_k K_rough + (1 - w_k) K_stiff (w_k = 1 / (1 + lam_k / lam_med)), each adapted on
        its own w- or (1 - w)-weighted innovations;
      step-aware prediction (--kal_pred 1): before the update the filter predicts the gradient change its own last step caused,
        g_pred = C - c lr lam D_prev (lam: KronQ's curvature, unscaled; c per layer learned online by regressing the raw innovation
        on - lr lam D_prev, clamped >= 0, so no absolute scale is needed), then C <- g_pred + K (g - g_pred).
      rotation (--kal_rot 1): at a basis refresh the gain is raised by the share of the tracked coordinates that turned,
        K <- K + rot (1 - K), rot = 1 - mean diag(V_S)^2 mean diag(V_A)^2; it then relaxes by the usual whitening rule;
      uncertainty step (--kal_unc 1): D = m / sqrt(m^2 + K r), r = max(v_hat - m^2, 0) the per-step noise, K r the filter's posterior
        variance, instead of Adam's m / sqrt(v_hat);
      implicit prediction (--kal_pred 2): C_pred = C / (1 + c lr lam / sqrt(v_hat)) (backward-Euler: a contraction on every mode; the
        explicit form --kal_pred 1 diverged on the stiffest modes, 2026-10-17);
      adaptive second moment (--kal_vgain 1): v <- v + K (g^2 - v) with the filter's per-layer gain (bias-corrected) instead of beta2;
      per-mode gain (--kal_permode 1): K_k = K_layer exp(delta_k). K_layer is the single-gain filter's per-layer gain (fast, pooled
        evidence); delta_k (fp32 tensor, start 0) is a slow per-mode deviation, delta <- clamp(delta + eta (rho - mean rho), -4, 4),
        rho = e_t e_t-1 / (e_t^2 + e_t-1^2) (--kal_pm_eta eta), moved between bases with the bases. (2026-10-17: the first version, an
        independent per-mode gain started at 1, adapted ~10x too slowly early and was 4-6x worse at step 1000.)
    One extra tensor per weight (the previous innovation, bf16), as swin_kalman.py; plus the per-mode gain if used."""
    def __init__(self, *args, b2=0.95, eps=1e-8, r=0.0, p=1.0, k0=1.0, eta=0.05, kmin=0.02, groups=False, pred=False, permode=False, pm_eta=0.01, rot=False, unc=False, vgain=False, **kw):
        super().__init__(*args, **kw); self.b2, self.eps, self.r, self.p = b2, eps, r, p
        self.k0, self.eta, self.kmin, self.groups, self.pred, self.permode, self.pm_eta = k0, eta, kmin, groups, pred, permode, pm_eta
        self.rot, self.unc, self.vgain = rot, unc, vgain
        if permode or rot:
            self._K = [torch.zeros(L.u.shape, device=L.u.device) for L in self.layers] if permode else None; self._V = [{} for _ in self.layers]   # _K holds delta_k (log-ratio to the layer gain)
            self._tr = [(L.S.transport, L.A.transport) for L in self.layers]
            for l_, L in enumerate(self.layers):
                for side, B in (('S', L.S), ('A', L.A)):
                    def rec(T, V, s_, squared=False, _o=B.transport, _l=l_, _side=side): self._V[_l][_side] = V; return _o(T, V, s_, squared)
                    B.transport = rec
        dev = self.layers[0].C.device; z = lambda v: torch.full((), float(v), device=dev)
        n = len(self.layers); self._k = 0; self._w = [None] * n; self._eprev = [None] * n
        self._st = [dict(Kr=z(k0), Ks=z(k0), ar=z(0), br=z(1e-30), as_=z(0), bs=z(1e-30), pr=z(1), ps=z(1), pv=z(1), c=z(0), t=0) for _ in range(n)]
        for L in self.layers: L.u.zero_()
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1; S = self._st[l]; gf = g.float()
            if self._w[l] is None or not has_prev:
                lam = Se[:, None] * Ae[None, :]; live = lam > reltol * lam.max(); lv = lam[live & (lam > 0)].float()
                # median of the non-zero spectrum: SOAP-style factors (--kq_swap) from batch-gradient Grams are low-rank, so most
                # eigenvalues are exactly 0 and the plain median would be 0 (w = NaN)
                med = torch.quantile(lv[torch.randperm(len(lv), device=lv.device)[:200000]], 0.5) if len(lv) else torch.ones((), device=lam.device)
                self._w[l] = (live, torch.where(live, 1.0 / (1.0 + (lam / med).clamp_min(0) ** self.p), torch.ones_like(lam)), (lam / med).float())
            live, w, lamr = self._w[l]
            Cf = C.float(); v0 = u.float()
            if self.rot and not self.permode and self._V[l]:  # basis refreshed: raise the gain by the share of each coordinate that turned
                ov = []
                for side in ('S', 'A'):
                    Vf, Vr = self._V[l][side]; d2 = torch.diagonal(Vf, dim1=-2, dim2=-1).pow(2).reshape(-1)
                    if Vr is not None: d2 = torch.cat([d2, torch.diagonal(Vr).pow(2)])
                    ov.append(d2.mean())
                rot = (1 - ov[0] * ov[1]).clamp(0, 1); S['Kr'] = S['Kr'] + rot * (1 - S['Kr']); self._V[l] = {}
            if self.pred and has_prev and S['t'] > 0:
                bc = torch.where(w > 0, 1 - (S['pr'] ** w) * (S['ps'] ** (1 - w)), torch.ones_like(w)).clamp_min(1e-12)
                Dp = torch.where(live, (Cf / bc) / ((v0 / (1 - self.b2 ** S['t'])).sqrt() + self.eps), torch.zeros_like(Cf))
                pch = -lr_t * lamr * Dp                          # predicted gradient change from the last step (up to the scale c)
                e0 = gf - Cf; num = (e0 * pch).sum(); den = (pch * pch).sum()
                S['c'] = (0.9 * S['c'] + 0.1 * num / (den + 1e-30)).clamp_min(0)
                if self.pred == 2:                            # implicit (backward-Euler) form: a contraction for every mode, cannot flip or grow
                    Cp = Cf / (1 + S['c'] * lr_t * lamr / ((v0 / (1 - self.b2 ** S['t'])).sqrt() + self.eps))
                else:
                    Cp = Cf + S['c'] * pch
            else:
                Cp = Cf
            e = gf - Cp
            if self.permode:                                  # per-mode gain = the per-layer gain x exp(delta_k); no host syncs
                if self._V[l]:                                # delta moved with the basis (squared overlaps: weighted means)
                    tS, tA = self._tr[l]; self._K[l] = tA(tS(self._K[l], self._V[l]['S'], 'L', True), self._V[l]['A'], 'R', True); self._V[l] = {}
                if self._eprev[l] is not None and has_prev:
                    ep = self._eprev[l].float()               # per-layer gain, as the single-gain filter (pooled innovations)
                    S['ar'] = 0.9 * S['ar'] + 0.1 * (e * ep).sum(); S['br'] = 0.9 * S['br'] + 0.1 * (e * e).sum()
                    S['Kr'] = (S['Kr'] * torch.exp(self.eta * S['ar'] / (S['br'] + 1e-30))).clamp(self.kmin, 1.0)
                    rho = e * ep / (e * e + ep * ep + 1e-30)  # per-mode deviation: slow, layer mean removed (the layer gain does that part)
                    self._K[l] = (self._K[l] + self.pm_eta * (rho - rho.mean())).clamp(-4.0, 4.0)
                self._eprev[l] = e.to(torch.bfloat16)
                Kmode = (S['Kr'] * torch.exp(self._K[l])).clamp(self.kmin, 1.0)
                Cn = Cp + Kmode * e; C.copy_(Cn.to(C.dtype)); S['pr'] = S['pr'] * (1 - S['Kr']); S['t'] += 1
                v = v0.mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); u.copy_(v.to(u.dtype))
                D = torch.where(live, (Cn / (1 - S['pr']).clamp_min(1e-12)) / ((v / (1 - self.b2 ** S['t'])).sqrt() + self.eps), torch.zeros_like(Cn))
                if self.r > 0:
                    E = torch.where(live, w * torch.sign(Cn), torch.zeros_like(Cn)); D = D + self.r * (D.norm() / (E.norm() + 1e-30)) * E
                return D
            if self._eprev[l] is not None and has_prev:
                ep = self._eprev[l].float()
                if self.groups:
                    S['ar'] = 0.9 * S['ar'] + 0.1 * (w * e * ep).sum(); S['br'] = 0.9 * S['br'] + 0.1 * (w * e * e).sum()
                    S['as_'] = 0.9 * S['as_'] + 0.1 * ((1 - w) * e * ep).sum(); S['bs'] = 0.9 * S['bs'] + 0.1 * ((1 - w) * e * e).sum()
                    S['Kr'] = (S['Kr'] * torch.exp(self.eta * S['ar'] / (S['br'] + 1e-30))).clamp(self.kmin, 1.0)
                    S['Ks'] = (S['Ks'] * torch.exp(self.eta * S['as_'] / (S['bs'] + 1e-30))).clamp(self.kmin, 1.0)
                else:
                    S['ar'] = 0.9 * S['ar'] + 0.1 * (e * ep).sum(); S['br'] = 0.9 * S['br'] + 0.1 * (e * e).sum()
                    S['Kr'] = (S['Kr'] * torch.exp(self.eta * S['ar'] / (S['br'] + 1e-30))).clamp(self.kmin, 1.0); S['Ks'] = S['Kr']
            self._eprev[l] = e.to(torch.bfloat16)
            Kmode = w * S['Kr'] + (1 - w) * S['Ks'] if self.groups else S['Kr']   # the gain after this step's adaptation (as swin_kalman.py)
            Cn = Cp + Kmode * e; C.copy_(Cn.to(C.dtype))
            S['pr'] = S['pr'] * (1 - S['Kr']); S['ps'] = S['ps'] * (1 - S['Ks']); S['t'] += 1
            if self.vgain:                                    # second moment with the filter's own (per-layer) gain instead of a fixed beta2
                v = v0 + S['Kr'] * (gf * gf - v0); S['pv'] = S['pv'] * (1 - S['Kr']); vh = v / (1 - S['pv']).clamp_min(1e-12)
            else:
                v = v0.mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); vh = v / (1 - self.b2 ** S['t'])
            u.copy_(v.to(u.dtype))
            bc = (1 - (S['pr'] ** w) * (S['ps'] ** (1 - w))).clamp_min(1e-12) if self.groups else (1 - S['pr']).clamp_min(1e-12)
            if self.unc:                                      # step from the estimate and its uncertainty: m / sqrt(m^2 + K r), r = per-step noise
                mh = Cn / bc; rr = (vh - mh * mh).clamp_min(0); D = torch.where(live, mh / ((mh * mh + Kmode * rr).sqrt() + self.eps), torch.zeros_like(Cn))
            else:
                D = torch.where(live, (Cn / bc) / (vh.sqrt() + self.eps), torch.zeros_like(Cn))
            if self.r > 0:
                E = torch.where(live, w * torch.sign(Cn), torch.zeros_like(Cn)); D = D + self.r * (D.norm() / (E.norm() + 1e-30)) * E
            return D
        self._upd = upd

    def _push(self, L, g):                                   # as KronQAdam's (drives KronQ's adaptive refresh period)
        t = max(self.t, 1); v = L.u.float(); return (L.C.float() / (1 - 0.9 ** t)) / ((v / (1 - self.b2 ** t)).sqrt() + self.eps)

    def step(self, lr=None):
        self._k = 0
        with swapped(kronq_lm, self._upd): super().step(lr)


class KronQFused(KronQLM):
    """One fused per-mode operator (TEST, 2026-10-16; --kq_step fused). In KronQ's basis, per mode k:
        D_k = ( |m_hat_k| / sqrt(v_hat_k) + r w_k ) sign(m_k)
    the evidence-based Adam step size plus a floor r w_k on rough modes (exploration), w_k = 1 / (1 + lam_k / lam_med); and a per-mode
    momentum horizon set by the same smooth curvature weight, beta1_k = 1 - 1 / N_k, N_k = N_rough + (N_stiff - N_rough) (1 - w_k)
    (stiff modes average longer). lam: KronQ's own curvature, only ratios used; recomputed at each basis refresh. v lives in L.u
    (b2 --adam_b2). No norms, no extra state beyond Adam's two moments; the momentum is kept in fp32 (long horizons in bf16 would round).
    Same cost per step as Adam's step in KronQ's basis."""
    def __init__(self, *args, b2=0.95, eps=1e-8, r=0.1, n_rough=10.0, n_stiff=100.0, **kw):
        super().__init__(*args, mom_bf16=False, **kw); self.b2, self.eps, self.r, self.nr, self.ns = b2, eps, r, n_rough, n_stiff
        self._c = [None] * len(self.layers); self._k = 0; self._ts = [0] * len(self.layers)
        for L in self.layers: L.u.zero_()
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1
            if self._c[l] is None or not has_prev:
                lam = Se[:, None] * Ae[None, :]; live = lam > reltol * lam.max(); lv = lam[live].float()
                med = torch.quantile(lv[torch.randperm(len(lv), device=lv.device)[:200000]], 0.5)
                w = torch.where(live, 1.0 / (1.0 + lam / med), torch.ones_like(lam))
                beta = 1.0 - 1.0 / (self.nr + (self.ns - self.nr) * (1.0 - w))
                self._c[l] = (live, w, beta)
            live, w, beta = self._c[l]; gf = g.float()
            C.mul_(beta).add_((1 - beta) * gf)
            v = u.float().mul_(self.b2).add_(gf * gf, alpha=1 - self.b2); u.copy_(v.to(u.dtype))
            self._ts[l] += 1; t = self._ts[l]
            mh = C / (1 - beta ** t); vh = v / (1 - self.b2 ** t)
            D = (mh.abs() / (vh.sqrt() + self.eps) + self.r * w) * torch.sign(mh)
            return torch.where(live, D, torch.zeros_like(D))
        self._upd = upd

    def _push(self, L, g):
        return torch.sign(L.C.float())

    def step(self, lr=None):
        self._k = 0
        with swapped(kronq_lm, self._upd): super().step(lr)


class KronQReg(KronQAdam):
    """Regression + exploration (TEST, 2026-10-16; --kq_step reg): Adam's step in KronQ's basis (KronQAdam: m_hat / sqrt(v_hat)) plus a
    sign step weighted continuously toward the low-curvature modes, w_k = 1 / (1 + (lam_k / lam_med)^p) (lam_med: the layer's median
    live curvature, recomputed at each basis refresh; only ratios of KronQ's lam are used), scaled per layer to r times the norm of
    the Adam step (--reg_r r, --reg_p p). r = 0 is KronQAdam. Run with --kq_probe emp for the residual-weighted basis."""
    def __init__(self, *args, r=0.0, p=1.0, mode='sign', **kw):
        super().__init__(*args, **kw); self.r, self.p, self.mode = r, p, mode; self._w = [None] * len(self.layers); self._k = 0
        base = self._upd
        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            l = self._k; self._k += 1
            D = base(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol)
            if self.r <= 0: return D
            if self._w[l] is None or not has_prev:
                lam = Se[:, None] * Ae[None, :]; live = lam > reltol * lam.max(); lv = lam[live].float()
                med = torch.quantile(lv[torch.randperm(len(lv), device=lv.device)[:200000]], 0.5)
                self._w[l] = torch.where(live, 1.0 / (1.0 + (lam / med).clamp_min(0) ** self.p), torch.zeros_like(lam))
            E = self._w[l] * (torch.sign(C.float()) if self.mode == 'sign' else C.float())   # agg: the momentum itself, re-weighted toward low curvature
            return D + self.r * (D.norm() / (E.norm() + 1e-30)) * E
        self._upd = upd

    def step(self, lr=None):
        self._k = 0; super().step(lr)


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
p.add_argument('--nval', type=int, default=512); p.add_argument('--rollout', type=int, default=50); p.add_argument('--rollout_starts', type=int, default=16)
p.add_argument('--lr', type=float, default=1e-4); p.add_argument('--lr_adam', type=float, default=5e-4); p.add_argument('--warmup', type=int, default=0)
p.add_argument('--wd_abs', type=float, default=0.0, help='decay per step at peak lr')
p.add_argument('--twin', type=int, default=0, help='TEST: carry a shadow of the other optimizer (soap for kronq, kronq for soap) on this trajectory')
p.add_argument('--twin_lr', type=float, default=0.0); p.add_argument('--twin_dir', default='')
p.add_argument('--dec_plain', type=float, default=0.0, help='TEST: decoupled decay per step at peak lr on KronQ weights except q, k (follows the lr schedule)')
p.add_argument('--dec_sel', type=float, default=0.0, help='TEST: curvature-selective decay per step at peak lr, mode rate dec_sel / (1 + lam / lam_med), q, k excluded')
p.add_argument('--dec_every', type=int, default=10)
p.add_argument('--dec_qk', type=float, default=0.0, help='TEST: curvature-selective decay on q, k with its per-head radial part removed (changes only the head direction, not its norm)')
p.add_argument('--qk_sphere', type=float, default=0.0, help='TEST: per head of q and k, remove the radial part of each step and hold the head rows of [W|b] at qk_sphere x their initial norm (0 = off)')
p.add_argument('--f_r', type=float, default=0.1); p.add_argument('--f_nr', type=float, default=10.0); p.add_argument('--f_ns', type=float, default=100.0)
p.add_argument('--kq_probe', default='fisher', choices=['fisher', 'emp']); p.add_argument('--reg_r', type=float, default=0.0); p.add_argument('--reg_p', type=float, default=1.0); p.add_argument('--reg_mode', default='sign', choices=['sign', 'agg'])
p.add_argument('--pm_bulk', default='sign', choices=['sign', 'gn', 'gn_noise']); p.add_argument('--pm_stiff', type=float, default=0.1)
p.add_argument('--pm_b1', type=float, default=0.99); p.add_argument('--pm_b2', type=float, default=0.99)
p.add_argument('--kq_null', type=int, default=0, help='TEST: remove the per-head QK-norm null directions (the head rows of [W|b] of q and k) from each step')
p.add_argument('--kq_hz', type=float, default=50.0, help='kq_step long: time constant of the step EMA')
p.add_argument('--kq_log_mult', type=int, default=0); p.add_argument('--kq_log_modes', type=int, default=4096)
p.add_argument('--kq_step', default='sign', choices=['sign', 'adam', 'adamu', 'long', 'pm', 'reg', 'fused', 'kal']); p.add_argument('--adam_b2', type=float, default=0.95); p.add_argument('--kq_ceil_late', type=float, default=0.0); p.add_argument('--lr_pow', type=float, default=1.0); p.add_argument('--kq_ushrink', type=float, default=0.0); p.add_argument('--kq_ureset', type=int, default=0)
p.add_argument('--ckpt_dir', default=''); p.add_argument('--ckpt_at', default='0.1,0.2,0.3'); p.add_argument('--rewind', default='')
p.add_argument('--decay', choices=['tied', 'cut', 'constcut'], default='tied'); p.add_argument('--decay_cut', type=float, default=0.6667)
p.add_argument('--grad_clip', type=float, default=1.0, help='baselines only (the source clips at 1)')
p.add_argument('--kq_swap', type=int, default=0, help='TEST: KronQ basis from SOAP statistics (EMA factors of G G^T and G^T G of the batch gradient, as the Swin chat swin_kalman.py --kq_swap), no activation capture; all modes live')
p.add_argument('--kal_groups', type=int, default=0); p.add_argument('--kal_pred', type=int, default=0); p.add_argument('--kal_rot', type=int, default=0); p.add_argument('--kal_unc', type=int, default=0); p.add_argument('--kal_vgain', type=int, default=0)
p.add_argument('--kal_permode', type=int, default=0); p.add_argument('--kal_pm_eta', type=float, default=0.01)
p.add_argument('--soap_kalman', type=int, default=0); p.add_argument('--kal_k0', type=float, default=1.0); p.add_argument('--kal_eta', type=float, default=0.05); p.add_argument('--kal_kmin', type=float, default=0.02)
p.add_argument('--soap_b1', type=float, default=0.95, help='SOAP: first-moment beta (TEST ablation; source 0.95)'); p.add_argument('--soap_block', type=int, default=0, help='SOAP TEST: block-diagonal statistics of this size (0 = full)')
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
try: GIT = subprocess.run(['git', '-C', os.path.dirname(os.path.abspath(__file__)), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
except Exception: GIT = 'unknown'
torch.backends.cuda.matmul.allow_tf32 = bool(a.tf32); torch.backends.cudnn.allow_tf32 = bool(a.tf32)
DEV = 'cuda'; torch.manual_seed(a.seed); T0 = time.time()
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
def _loader():
    rng = np.random.default_rng(2000 + a.seed)
    while True:
        for c0 in rng.permutation(starts):
            x, y = pairs(int(c0)); _q.put((x, y / YSC))
threading.Thread(target=_loader, daemon=True).start()
for k in range(a.buffer):
    x, y = _q.get(); XB[k * CH:(k + 1) * CH] = x; YB[k * CH:(k + 1) * CH] = y
STAT['chunks'] = a.buffer; REPL = max(1, int(round(CH / a.batch))); _slot = [0]; _calls = [0]
_gs = torch.Generator(device='cpu'); _gs.manual_seed(1000 + a.seed)
def draw(m):
    _calls[0] += 1
    if _calls[0] % REPL == 0:
        t0 = time.time(); x, y = _q.get(); STAT['wait'] += time.time() - t0
        s0 = _slot[0] * CH; XB[s0:s0 + CH] = x; YB[s0:s0 + CH] = y; _slot[0] = (_slot[0] + 1) % a.buffer; STAT['chunks'] += 1
    idx = torch.randint(0, a.buffer * CH, (m,), generator=_gs)
    return XB[idx].to(DEV, non_blocking=True)[:, None], YB[idx].to(DEV, non_blocking=True)[:, None]
_vf = (torch.from_numpy(np.asarray(_OM[a.test0:a.test0 + a.nval + TL * (a.rollout + 1) + 1], dtype=np.float32)) - TM) / TS
XVA = _vf[:-TL].to(DEV)[:, None]; YVA = ((_vf[TL:] - _vf[:-TL]) / YSC).to(DEV)[:, None]; del _vf
print(f'h5 stream: {len(starts)} chunks of {CH} pairs ({NTR} pairs), buffer {a.buffer}, lead {TL}, YSC {YSC:.4g}, val {a.nval}', flush=True)

# ---------------- the optimizer
NOUT = HW[0] * HW[1]
if a.opt == 'kronq':
    gp = torch.Generator(device=DEV); gp.manual_seed(a.seed)
    opt = {'adam': KronQAdam, 'adamu': KronQAdamU, 'long': KronQLong, 'pm': KronQPM, 'reg': KronQReg, 'fused': KronQFused, 'kal': KronQKal}.get(a.kq_step, KronQLM)(net, lr=a.lr, lr_adam=a.lr_adam, loss='mse', exclude=tuple(x for x in a.kq_exclude.split(',') if x), u_clamp=a.u_clamp, stream=not a.kq_exclude,   # with the embeddings excluded the streamed probe would stop at the first q layer and miss k, v
                   weight_decay=a.wd_abs, lam_scale=2.0 / NOUT,
                  probe=a.kq_probe, **(dict(b2=a.adam_b2) if a.kq_step in ('adam', 'adamu') else dict(b2=a.adam_b2, r=a.reg_r, p=a.reg_p, mode=a.reg_mode) if a.kq_step == 'reg' else dict(b2=a.adam_b2, r=a.f_r, n_rough=a.f_nr, n_stiff=a.f_ns) if a.kq_step == 'fused' else dict(b2=a.adam_b2, r=a.reg_r, p=a.reg_p, k0=a.kal_k0, eta=a.kal_eta, kmin=a.kal_kmin, groups=bool(a.kal_groups), pred=a.kal_pred, permode=bool(a.kal_permode), pm_eta=a.kal_pm_eta, rot=bool(a.kal_rot), unc=bool(a.kal_unc), vgain=bool(a.kal_vgain)) if a.kq_step == 'kal' else dict(hz=a.kq_hz) if a.kq_step == 'long' else dict(bulk=a.pm_bulk, stiff=a.pm_stiff, b1s=a.pm_b1, b2s=a.pm_b2) if a.kq_step == 'pm' else {}), stats_rows=a.stats_rows, seed=a.seed, draw_probe=lambda shape: torch.randint(0, 2, shape, device=DEV, generator=gp).float() * 2 - 1)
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
        if a.soap_kalman:                   # TEST (2026-10-16): SOAP with the Swin chat's adaptive Kalman momentum (swin_kalman.py), one gain per tensor
            class SOAPK(SOAP):              # (matrices only; gains / biases keep beta1): C <- C + K (g - C) in SOAP's basis, K adapted to whiten the
                @torch.no_grad()
                def step(self, closure=None):   # innovations, K <- clamp(K exp(eta <e_t, e_t-1> / <e_t, e_t>), kmin, 1) with smoothed inner products
                    for group in self.param_groups:
                        for p in group['params']:
                            if p.grad is None: continue
                            grad = p.grad; state = self.state[p]
                            if 'step' not in state: state['step'] = 0
                            if 'exp_avg' not in state: state['exp_avg'] = torch.zeros_like(grad); state['exp_avg_sq'] = torch.zeros_like(grad)
                            if 'Q' not in state:
                                self.init_preconditioner(grad, state, precondition_frequency=group['precondition_frequency'], precondition_1d=group['precondition_1d'],
                                                         shampoo_beta=(group['shampoo_beta'] if group['shampoo_beta'] >= 0 else group['betas'][1]),
                                                         max_precond_dim=group['max_precond_dim'], merge_dims=group['merge_dims'])
                                self.update_preconditioner(grad, state, max_precond_dim=group['max_precond_dim'], merge_dims=group['merge_dims'], precondition_1d=group['precondition_1d'])
                                continue
                            gp = self.project(grad, state, merge_dims=group['merge_dims'], max_precond_dim=group['max_precond_dim'])
                            exp_avg, exp_avg_sq = state['exp_avg'], state['exp_avg_sq']; beta1, beta2 = group['betas']; state['step'] += 1
                            if p.dim() >= 2:
                                if 'K' not in state: state.update(K=a.kal_k0, ac=0.0, bc=1e-30, kprod=1.0, eprev=None)
                                e = gp - exp_avg; K = state['K']
                                if state['eprev'] is not None:
                                    state['ac'] = 0.9 * state['ac'] + 0.1 * float((e * state['eprev'].float()).sum()); state['bc'] = 0.9 * state['bc'] + 0.1 * float((e * e).sum())
                                    K = min(1.0, max(a.kal_kmin, K * math.exp(a.kal_eta * state['ac'] / state['bc']))); state['K'] = K
                                state['eprev'] = e.to(torch.bfloat16); exp_avg.add_(e, alpha=K); state['kprod'] *= (1 - K); bc1 = 1 - state['kprod'] + 1e-12
                            else:
                                exp_avg.mul_(beta1).add_(gp, alpha=1.0 - beta1); bc1 = 1.0 - beta1 ** state['step']
                            exp_avg_sq.mul_(beta2).add_(gp.square(), alpha=1.0 - beta2)
                            denom = exp_avg_sq.sqrt().add_(group['eps'])
                            step_size = group['lr'] * ((1.0 - beta2 ** state['step']) ** .5) / bc1 if group['correct_bias'] else group['lr']
                            ng = self.project_back(exp_avg / denom, state, merge_dims=group['merge_dims'], max_precond_dim=group['max_precond_dim'])
                            p.add_(ng, alpha=-step_size)
                            if group['weight_decay'] > 0.0: p.add_(p, alpha=(-group['lr'] * group['weight_decay']))
                            self.update_preconditioner(grad, state, max_precond_dim=group['max_precond_dim'], merge_dims=group['merge_dims'], precondition_1d=group['precondition_1d'])
            SOAP = SOAPK
        # the position-embedding conv sees only the fixed coordinate grid, so its input-side factor is near singular and SOAP's
        # update on it grew ~10x per step (2026-10-16, any lr); that one tensor gets SOAP's unpreconditioned path (Adam)
        pe = [net.pos_embed.weight]; dec = [q for q in dec if q is not net.pos_embed.weight]
        opt = SOAP([dict(params=dec, weight_decay=a.wd), dict(params=pe, weight_decay=a.wd, max_precond_dim=1, merge_dims=False),
                    dict(params=nod, weight_decay=0.0)], lr=a.lr, betas=(a.soap_b1, 0.95), precondition_frequency=10, merge_dims=True)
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
        if L.name.endswith('attn.q') or L.name.endswith('attn.k'):
            if a.dec_qk > 0 and step % a.dec_every == 0 and L.S.e is not None and L.A.e is not None:
                lam = L.S.e[:, None] * L.A.e[None, :]; live = lam > 1e-12 * lam.max(); med = lam[live].float().median()
                w = torch.where(live, 1.0 / (1.0 + lam / med), torch.ones_like(lam))
                with kronq_lm._fp32():
                    Wm = torch.cat([L.mod.weight.float(), L.mod.bias.float()[:, None]], 1)
                    dW = L.from_basis(L.to_basis(Wm) * (-a.dec_qk * a.dec_every * fac * w))
                HD = a.head_dim; Wh = Wm.reshape(-1, HD, Wm.shape[1]); dh = dW.reshape(-1, HD, Wm.shape[1])
                dh = dh - (dh * Wh).sum((1, 2), keepdim=True) / (Wh * Wh).sum((1, 2), keepdim=True).clamp_min(1e-30) * Wh   # tangent part only
                Wn = (Wh + dh).reshape(Wm.shape); L.mod.weight.copy_(Wn[:, :-1].to(L.mod.weight.dtype)); L.mod.bias.copy_(Wn[:, -1].to(L.mod.bias.dtype))
            continue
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

# ---------------- training
tw = 0.0
for step in range(START, a.steps + 1):
    fac = (min(1.0, step / a.warmup) if a.warmup else 1.0) * (1 - (step - 1) / a.steps) ** a.lr_pow; lr = a.lr * fac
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
        if a.opt == 'kronq' and a.kq_swap:
            with opt.capture(False): out = net(xb)            # SOAP's statistics come from the gradient: no activation capture
        else: out = net(xb)
        loss = F.mse_loss(out, yb)
    if (a.kq_null or a.qk_sphere) and a.opt == 'kronq':
        QK = [m_ for n_, m_ in net.named_modules() if n_.endswith('attn.q') or n_.endswith('attn.k')]; HD = a.head_dim
        if a.qk_sphere and 'QKN0' not in globals():          # initial per-head norms of [W | b] (8 numbers per layer)
            QKN0 = [torch.cat([m_.weight.detach(), m_.bias.detach()[:, None]], 1).reshape(-1, HD, m_.weight.shape[1] + 1).norm(dim=(1, 2)) for m_ in QK]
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
        if a.kq_swap:                                         # TEST: SOAP's statistics, factors G G^T and G^T G of the batch gradient
            with torch.no_grad(), kronq_lm._fp32():
                for L in opt.layers:
                    Gm = L.grad(); L.nS = kronq_lm._batch_factor(L.S, Gm.T.contiguous()); L.nA = kronq_lm._batch_factor(L.A, Gm)
        (MLOG.step(lr) if MLOG else opt.step(lr)); opt.zero_grad()
        if MLOG and step % 50 == 0: MLOG.flush()
        if a.dec_plain > 0 or a.dec_sel > 0 or a.dec_qk > 0: decay_step(step, fac)
        if a.kq_ramp > 0 and step < a.kq_ramp * a.steps: ceil_u(step / (a.kq_ramp * a.steps))
        if a.kq_ushrink > 0:
            for L in opt.layers: L.u.mul_(2.0 ** (-1.0 / a.kq_ushrink))
        if a.kq_ureset > 0 and step % a.kq_ureset == 0:
            for L in opt.layers: L.u.zero_()
        if a.kq_ceil_late > 0 and step > a.kq_ceil_late * a.steps:
            _c = a.u_clamp * (1 - (step / a.steps - a.kq_ceil_late) / (1 - a.kq_ceil_late))
            for L in opt.layers: L.u.clamp_(max=_c)
    else:
        opt.zero_grad(set_to_none=True); loss.backward()
        if a.grad_clip > 0: torch.nn.utils.clip_grad_norm_(net.parameters(), a.grad_clip)
        for g, b in zip(opt.param_groups, BASE): g['lr'] = b * fac
        opt.step()
    if (a.kq_null or a.qk_sphere) and a.opt == 'kronq':
        with torch.no_grad():                                 # per head: remove the step's component along the head's own rows of [W | b]
            for i_, (m_, (w0, b0)) in enumerate(zip(QK, QK0)):
                W0m = torch.cat([w0, b0[:, None]], 1).reshape(-1, HD, w0.shape[1] + 1); dW = torch.cat([m_.weight - w0, (m_.bias - b0)[:, None]], 1).reshape(-1, HD, w0.shape[1] + 1)
                coef = (dW * W0m).sum((1, 2), keepdim=True) / (W0m * W0m).sum((1, 2), keepdim=True).clamp_min(1e-30); dW = dW - coef * W0m
                Wn = W0m + dW
                if a.qk_sphere:                               # back onto the sphere: each head at qk_sphere x its initial norm
                    Wn = Wn * (a.qk_sphere * QKN0[i_] / Wn.norm(dim=(1, 2)).clamp_min(1e-30))[:, None, None]
                Wn = Wn.reshape(w0.shape[0], -1); m_.weight.copy_(Wn[:, :-1]); m_.bias.copy_(Wn[:, -1])
    torch.cuda.synchronize(); tw += time.time() - t0
    if upd_now:
        with torch.no_grad(): emit('rel_upd', {n_: float((q - W0[n_]).norm() / (W0[n_].norm() + 1e-30)) for n_, q in net.named_parameters()}, step)
        del W0
    if step % 50 == 0: emit('train_batch_loss', float(loss.detach()), step)
    if step in CKPT:
        torch.save({n_: q.detach().cpu() for n_, q in net.named_parameters()}, f'{a.ckpt_dir}/W_{step}.pt'); open(f'{a.ckpt_dir}/W_{step}.pt.ok', 'w').close()
    if step % a.eval_every == 0 or step == a.steps:
        v = val_mse(); emit('val', v, step)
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
            xr = xr + YSC * net(xr); xt = XVA[st0 + TL * k]
            emit('roll_nmse', float(((xr - xt) ** 2).mean()) / var0, k)
    print('rollout nmse ' + ' '.join(f"h{r['step']}:{r['value']:.3g}" for r in rows if r['metric'] == 'roll_nmse' and r['step'] in (1, 2, 5, 10, 20, 50)), flush=True)
emit('h5_stream', dict(chunks=STAT['chunks'], passes=STAT['chunks'] * CH / NTR, wait_s=round(STAT['wait'], 1)), a.steps)
emit('wall', dict(total=time.time() - T0, train=tw, s_per_step=tw / max(1, step)), a.steps)
emit('peak_gib', torch.cuda.max_memory_allocated() / 2**30, a.steps)
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
with open(a.out, 'w') as fh:
    for r in rows: fh.write(json.dumps(r) + '\n')
print(f'{a.opt} swin E{E} D{D}: val {vals[-1]:.5g} train {tw:.0f}s ({tw / max(1, step):.3f} s/step) peak {torch.cuda.max_memory_allocated() / 2**30:.1f} GiB wall {time.time() - T0:.0f}s', flush=True)
