"""KronQX: TEST VARIANTS of the main optimizer's curvature statistics (2026-10-15). Does not edit kronq_main.py: subclasses KronQ and
replaces only how the two Kronecker factors are obtained; the push (momentum, learned multiplier x sign, hypergradient, clamp), the
refresh, the transport, the numerics and the decay are KronQ's own (step() below is kronq_main.KronQ.step with the statistics part
swapped and, for 'aonly', the output side left in ordinary coordinates).

mode
  probe     reference: KronQ exactly (random +-1 probe, one extra backward to the layer outputs)
  fused     same statistics as probe, but the loss and probe backward run as ONE hand-written backward over 2B stacked rows (the
            MLP is plain: z = [a, 1] W^T, gelu); the forward keeps no autograd graph. Call fused_backward(out, y) instead of
            loss.backward(). Same arithmetic; tests the per-step overhead
  emp       empirical Fisher: the output-side factor from the loss's own per-sample output gradients (z.grad from the ordinary
            backward, no extra backward); the input side as KronQ
  gradfac   Shampoo / SOAP factors: L = EMA(G G^T) (output side), R = EMA(G^T G) (input side) from the batch-mean gradient
            G = [dW | db]; no activation statistics, no probe
  aonly     input side only: A from the activations, no output-side basis (rows stay in ordinary coordinates, unit output
            factor in the live mask); no probe
  severy    A every statistics step, the probe (and S) only every s_every steps
  kfra      no probe: S from the top down (KFRA, Botev, Ritter & Barber 2017): S_top = I (the probe's expectation for squared
            loss), S_l = (W_{l+1}^T S_{l+1} W_{l+1}) o E[b b^T], b = gelu'(z_l), with E[b b^T] ~ bbar bbar^T + diag(var b) from
            EMAs of the per-neuron mean and mean square of b (forward only); full matrices, recomputed every kfra_every steps,
            their diagonal blocks set as the S factors (KronQ's refresh then works on them as usual)
probe_rows (fused and probe): the probe runs on the first probe_rows rows of the batch (0 = all)
s_beta: EMA factor of the S statistics only (None = beta_stats); probe_rows 64 with s_beta 0.9875 holds as many samples as 256 rows at 0.95
tail_rot: at every S refresh, a random rotation (own generator) of the eigenvectors below each block's median eigenvalue, eigenvalues
            recomputed; the state is transported with the rotated basis (does the gain come from a noisy tail basis?)
s_noise_rows: N; add to each step's S block estimate (from k probe rows) symmetric Gaussian noise with the Wishart variance of an
            N-row estimate minus that of the k-row one, (1/N - 1/k)(B_ii B_jj + B_ij^2) (does the gain come from sampling noise as such?)
probe_layers: 'all' | 'last' | 'hidden' - which layers' S uses the first probe_rows rows (others use every row)
s_rw_rows: k; every probe row weighted by w ~ Gamma(mean 1, var m/k - 1) in S: the variance of a k-row subsample, every row kept
            (noise within the span of the samples, unlike s_noise_rows)
phase_t, rows_late, noise_late: from step phase_t on, the probe uses rows_late rows / S gets the noise of noise_late rows
            (None = unchanged); set by the harness (--kx_phase FRAC)
log_explore: every 25 steps, per layer, cos(dW_t, dW_{t-1}) and cos(dW_t, dW_{t-25}) of the update in ordinary coordinates (elog)
decay_mode: 'sq' (wd x (lr/lr_max)^2: falls faster than lr) | 'cut' (tied, 0 from decay_cut x the run on; default 2/3) |
            'constcut' (wd, independent of lr, until decay_cut, then 0) | 'linto' (wd x max(0, 1 - t / (decay_cut T)), independent of lr) | 'clamp' (online rule: per layer, every 50 steps, the fraction f of live multipliers at the upper clamp; the decay
            coefficient rho_l (decay per step at peak lr, applied tied to lr) is multiplied by e^+clamp_rate if f < clamp_target, by
            e^-clamp_rate otherwise; starts at weight_decay; kept in [1e-4, 1]) | 'clampg' (the same with ONE coefficient for all layers and
            f pooled over every layer's live modes) | 'uq' (rule v3: between uq_from and uq_to of the run, every 50 steps,
            log rho += clip(uq_gain (uq_target - q), +-uq_gain), q = the 99.9th percentile of u over live modes of layer 0 (uq_layer 0)
            or the largest over layers (uq_layer -1); one coefficient for all layers; frozen afterwards) | 'tied' (KronQ: wd x lr/lr_max) | 'const' (wd every step) | 'floor' (wd x max(lr/lr_max, decay_floor)) | 'hyper' (per-layer
            decay per step learned online, NOT tied to lr: log gamma_l += hyper_beta x s / sqrt(EMA s^2), s = <g_h, W_l> gamma_l, with
            g_h the current step's TRAINING gradient (taken at the weights the last decay produced; every hyper_every steps) or a
            gradient handed in by decay_hyper(); since W_new = (1 - gamma)(W - lr D), dL/dgamma = -<grad L(W_new), W_new>)
hyper_trace: use the multi-step derivative instead (IDBD-style): Z_l <- (1 - gamma) Z_l - W_l after every step's decay, the derivative
            of the weights with respect to a decay held constant over the past; dL/dgamma = <g, Z> (the one-step form misses the benefit that
            builds up over ~1/gamma steps: short-horizon bias)
log_gstar: every 100 steps, per layer, the decay the equilibrium model predicts: a mode with multiplier w, mean gradient sign m and
            weight theta (in the basis) settles at |theta| = w lr m / gamma under push and decay; matching that shrinkage to the Wiener
            one at signal-to-noise s = 1 (half kept) gives gamma* = w lr (2 Phi(1) - 1) / |theta| on modes near s = 1; m from an EMA (0.98)
            of sign(g) per mode, transported with the basis; s from m = 2 Phi(s) - 1; band s in [0.7, 1.4]. Logged with the applied gamma (glog)
dswitch: (t_switch, wd_new): the tied decay coefficient becomes wd_new from step t_switch on (the decay-switch experiment)
log_full: (t_dense_from, t_dense_to): statistics every 10 steps inside the window, every 100 outside (flog, one dict per layer):
            factor spectra (A, S: top, median, effective rank, top-1 % share), per decile of the Kronecker eigenvalue lambda over live
            modes (weight in the basis |theta|, |gradient|, |momentum|, mean u, upper / lower clamp fractions, sign agreement, step energy
            e^2u), weight and update norms, cos(gradient, weights), the train batch loss is logged by the harness
log_gsnr: every gsnr_every steps, per layer, the within-batch gradient signal-to-noise per mode from the loss's per-sample gradients
            (per-sample gradient of mode (i,j) = (U_S^T d_n)_i (U_A^T a_n)_j, so its second moment is one product of the squared rotated
            vectors) and the step's estimated transfer ratio: tau_k = max(0, 1 - var_k / (B mean_k^2)) (Liu et al. 2020's one-step
            generalisation ratio B r / (B r + 1) with the debiased r), est = sum tau_k d_k / sum d_k with d_k = e^u_k sign(C_k) mean_k the
            mode's first-order training decrease. If the harness hands in a held-out gradient (gv, scoring only), the measured ratio
            <gv, D> / <g, D> is logged next to it (nlog). Also POOLED per lambda decile (the per-mode, one-batch tau is noise: its mean
            0.153 is the pure-noise value E max(0, 1 - 1/chi2_1)): sums over the decile's modes of mean^2 - var/B (signal), var/B (noise)
            and the step's first-order decrease d_k, so the decile's transfer factor can be formed after averaging over evaluations
slow_hold: c; until c x the run, the push is zero on each layer's SLOW half of the live Kronecker modes (lambda below the layer's
            median over live modes, estimated every 50 steps); the momentum keeps accumulating (mechanism test B)
decay_sel: 'all' | 'slow' | 'fast'; with 'slow' / 'fast' the decay is applied in the basis to that half of the modes only (on [W | b];
            the bias column's share is small; mechanism test C)
prenorm: LayerNorm (no learned gain or bias) on every hidden layer's pre-activation, z -> LN(z) -> act: the hidden layers' [W | b] are then
            exactly scale-invariant (the norm-layer setting of transformers)
anchor_rho: rho; decay pulls the weight part toward a running average of itself, W <- W - gamma (W - Wbar), Wbar <- (1 - rho) Wbar + rho W,
            instead of toward zero: forgets recent unreinforced changes without shrinking the scale
fixnorm: after every step the hidden layers' [W | b] are rescaled to their norm at step 1
decay_layers: None (all) or a set of layer indices that get decay
angular_layers: set of layer indices whose step is scaled by rms(W) / rms(W at step 1): KronQ's step at the start, then a constant rotation
            speed as the weights grow (for scale-invariant, norm-followed weights; one norm per matrix per step)
norm_sched: {layer: (steps, norms)}; after every step those layers' weight part is rescaled to the norm interpolated at the current step
            (the norm trajectory of another run, e.g. one with decay: isolates the rotation-speed effect of decay in norm-followed layers)
log_sat: every 25 steps, per layer: the fraction of live modes whose gradient sign agrees with the previous push (about 0.5 =
            saturated: the momentum is noise there) and the fractions of u at the lower / upper clamp (slog)
s_lag: S is updated from the PREVIOUS step's probe gradients (no sample shared with the current gradient)
out_identity: the last layer's S is the identity (its exact expectation under the +-1 probe for squared loss), never estimated
u_smooth: kappa; after every refresh u <- (1 - kappa) u + kappa (mean of u over the rows of the same S block) (does it come from
            averaging the learned multipliers?)
kdrift_every: every k steps, the EXACT empirical kernel on a fixed probe set (kd_x, kd_y; m samples) for nr fixed random
            output directions r: K = sum_r sum_l (a_l a_l^T) o (d_l^r d_l^r^T), d_l^r the per-sample backprop of r^T f to z_l (exact
            for an MLP: the per-sample gradient of layer l is d (x) [a, 1]). Logged per measurement (kdlog): step, steps since the last
            one, sum of lr over them, ||dK||_F / ||K_prev||_F, the off-diagonal share of V_prev^T dK V_prev (rotation in the previous
            eigenframe), the subspace distance of the top-8 / 32 / 128 eigenvectors (1 - ||V1^T V2||_F^2 / k), lambda_1, and the
            share of the residual energy (sum_r (V^T e_r)^2) beyond rank 8 / 32 / 128 (where the residual sits in the spectrum)
switch: (t_switch, period): from step t_switch on, every layer's refresh period is `period` (fixed; the switched-schedule test)
log_refresh: at every basis refresh record, per layer and side, the off-diagonal share of the current factor in the OLD basis,
            sqrt(1 - ||diag(U_old^T F U_old)||^2 / ||U_old^T F U_old||^2) over all blocks (the factor-level form of the frame
            rotation, THEORY.md sec. 18), the steps since the last refresh and the period chosen; rlog = [t, layer, side, off, dt, period]
"""
import math, torch
from kronq_main import KronQ, _update_c, _fp32

MODES = ('probe', 'fused', 'emp', 'gradfac', 'aonly', 'severy', 'kfra')


def _gelu_d(z):
    """derivative of the exact (erf) gelu."""
    return 0.5 * (1.0 + torch.erf(z * 0.7071067811865476)) + z * torch.exp(-0.5 * z * z) * 0.3989422804014327


class KronQX(KronQ):
    def __init__(self, *args, mode='probe', s_every=4, probe_rows=0, kfra_every=10, s_beta=None, tail_rot=False, u_smooth=0.0, s_noise_rows=0, probe_layers='all', s_rw_rows=0, out_identity=False, s_lag=False, hyper_src='train', decay_mode='tied', decay_cut=2.0 / 3.0, clamp_target=3e-4, clamp_rate=0.07, uq_target=3.0, uq_gain=0.1, uq_layer=0, uq_from=0.05, uq_to=0.3, decay_floor=0.3, hyper_beta=0.03, hyper_init=1e-3, **kw):
        assert mode in MODES, mode
        super().__init__(*args, **kw)
        self.mode = mode; self._gz = None; self.s_every, self.probe_rows, self.kfra_every = s_every, probe_rows, kfra_every
        self.s_beta, self.tail_rot, self.u_smooth, self.s_noise_rows = s_beta, tail_rot, u_smooth, s_noise_rows
        self.probe_layers, self.s_rw_rows, self.out_identity = probe_layers, s_rw_rows, out_identity
        self.s_lag = s_lag; self._gz_prev = None
        self.decay_mode, self.decay_floor, self.hyper_beta = decay_mode, decay_floor, hyper_beta
        self.lg = [math.log(hyper_init)] * self.L; self._hr = [None] * self.L; self.dlog = []; self.hyper_src = hyper_src; self.hyper_every = 10
        self.log_sat = False; self.slog = []; self.hyper_trace = False; self._Z = [None] * self.L
        self.log_gstar = False; self.glog = []; self._ms = [None] * self.L
        self.dswitch = None; self.log_full = None; self.flog = []; self.last_loss = None
        self.log_gsnr = False; self.gsnr_every = 50; self.nlog = []; self._gv = None
        self.slow_hold = 0.0; self.decay_sel = 'all'; self._lmed = [None] * self.L
        self.decay_layers = None; self.angular_layers = set(); self._rms0 = [None] * self.L; self.norm_sched = {}
        self.prenorm = False; self.fixnorm = False; self.anchor_rho = None; self._anchor = [None] * self.L; self._norm0 = [None] * self.L
        self.decay_cut = decay_cut
        self.uq_target, self.uq_gain, self.uq_layer, self.uq_from, self.uq_to, self.total_steps = uq_target, uq_gain, uq_layer, uq_from, uq_to, None
        self.clamp_target, self.clamp_rate = clamp_target, clamp_rate; self.rho = [self.h['weight_decay']] * self.L; self.clog = []; self.log_uq = False; self.qlog = []
        self.phase_t = self.rows_late = self.noise_late = None; self.log_explore = False; self.elog = []; self._dw1 = [None] * self.L; self._dw25 = [None] * self.L
        self._rg = torch.Generator(device=self.dev); self._rg.manual_seed(1234)
        if mode in ('fused', 'kfra'): assert self.act is torch.nn.functional.gelu, 'written for gelu'
        self.bm = [None] * self.L; self.bq = [None] * self.L          # kfra: EMA of the per-neuron mean and mean square of gelu'(z)
        self.log_refresh = False; self.rlog = []; self._last = [0] * self.L; self.switch = None
        self.kd_spec = False; self.kslog = []
        self.kdrift_every = 0; self.kd_x = self.kd_y = self.kd_r = None; self.kdlog = []; self._kd_prev = None; self._lrsum = 0.0

    @staticmethod
    def _offshare(B):
        """off-diagonal share of B's current factor in B's current (old) basis; None before the first basis."""
        if B.U is None or B.F is None: return None
        M = torch.bmm(torch.bmm(B.U.transpose(1, 2), B.F), B.U); tot = float((M * M).sum()); dg = float((M.diagonal(dim1=1, dim2=2) ** 2).sum())
        if B.rem and B.Ur is not None:
            Mr = B.Ur.T @ B.Fr @ B.Ur; tot += float((Mr * Mr).sum()); dg += float((Mr.diagonal() ** 2).sum())
        return math.sqrt(max(1.0 - dg / max(tot, 1e-300), 0.0))

    def forward(self, x, keep=False):
        if self.mode == 'fused' and keep:
            with torch.no_grad(): return super().forward(x, keep=True)
        if self.prenorm:
            h = x; a_list = []; z_list = []
            for l in range(self.L):
                a_aug = torch.cat([h, torch.ones(h.shape[0], 1, device=h.device, dtype=h.dtype)], 1); z = a_aug @ self.Wt[l].T
                if keep: a_list.append(a_aug.detach()); z_list.append(z)
                h = self.act(torch.nn.functional.layer_norm(z, z.shape[-1:])) if l < self.L - 1 else z
            if keep: self.cache = dict(a=a_list, z=z_list)
            out = h
        else: out = super().forward(x, keep)
        if keep and self.log_gsnr and (self.t + 1) % self.gsnr_every == 0:
            for z in self.cache['z']: z.retain_grad()
        if keep and self.mode == 'emp':
            for z in self.cache['z']: z.retain_grad()
        return out

    def stats_now(self):
        """is the coming step a statistics step (same rule as KronQ.step)."""
        return self.t % max(1, self.h['stats_every']) == 0

    @torch.no_grad()
    def fused_backward(self, out, y):
        """mean-squared-error gradients of every [W | b] and, on statistics steps, the probe's output-side gradients, in one backward
        over stacked rows [loss; probe]. Sets Wt[l].grad and self._gz."""
        B = out.shape[0]; st = self.stats_now(); k = self.probe_rows if 0 < self.probe_rows < B else B
        d = 2.0 * (out - y) / out.numel()
        if st: d = torch.cat([d, self.draw_probe((k, out.shape[1]))], 0)
        a, z = self.cache['a'], self.cache['z']; gz = [None] * self.L
        for l in range(self.L - 1, -1, -1):
            W = self.Wt[l]
            g = d[:B].T @ a[l]
            if W.grad is None: W.grad = g
            else: W.grad.copy_(g)
            if st: gz[l] = d[B:]
            if l > 0:
                gd = _gelu_d(z[l - 1]); d = (d @ W[:, :-1]) * (torch.cat([gd, gd[:k]], 0) if st else gd)
        self._gz = gz if st else None

    @torch.no_grad()
    def _kfra(self):
        """S factors of every layer from the top down (module docstring)."""
        with _fp32():
            n = self.Wt[-1].shape[0]; S = torch.eye(n, device=self.dev)
            for l in range(self.L - 1, -1, -1):
                B_ = self.S[l]; nb = B_.nf * B_.b
                B_.F = torch.stack([S[i * B_.b:(i + 1) * B_.b, i * B_.b:(i + 1) * B_.b] for i in range(B_.nf)]).clone()
                B_.Fr = S[nb:, nb:].clone() if B_.rem else None
                if l == 0: break
                W = self.Wt[l][:, :-1].float(); M = W.T @ S @ W
                bm, bq = self.bm[l - 1], self.bq[l - 1]
                S = M * (bm[:, None] * bm[None, :]); S.diagonal().add_(M.diagonal() * (bq - bm * bm).clamp(min=0))

    @torch.no_grad()
    def kernel(self, x, y, R):
        """exact empirical kernel (m x m) of the projected outputs R (nr x nout) on x, eigenpairs (descending), residual energy per mode."""
        with _fp32():
            a, z, h = [], [], x
            for l in range(self.L):
                at = torch.cat([h, torch.ones(h.shape[0], 1, device=h.device)], 1); a.append(at); zz = at @ self.Wt[l].T; z.append(zz)
                h = self.act(zz) if l < self.L - 1 else zz
            AG = [ai @ ai.T for ai in a]; K = torch.zeros(x.shape[0], x.shape[0], device=x.device, dtype=torch.float64)
            E = (h - y) @ R.T                                               # residual along each direction (m x nr)
            for r in R:
                d = r[None, :].expand(x.shape[0], -1)
                for l in range(self.L - 1, -1, -1):
                    K += (AG[l] * (d @ d.T)).double()
                    if l > 0: d = (d @ self.Wt[l][:, :-1]) * _gelu_d(z[l - 1])
            ev, V = torch.linalg.eigh(K); ev, V = ev.flip(0), V.flip(1)
            c2 = ((V.T @ E.double()) ** 2).sum(1)
        return K, ev, V, c2

    def _kdrift(self, t):
        K, ev, V, c2 = self.kernel(self.kd_x, self.kd_y, self.kd_r)
        if self.kd_spec: self.kslog.append([t, [float(x) for x in ev], [float(x) for x in c2]])      # full spectrum and residual energy per eigenmode
        tot = float(c2.sum()) + 1e-300; front = [round(float(c2[k:].sum()) / tot, 5) for k in (8, 32, 128)]
        if self._kd_prev is not None:
            Kp, Vp, tp, lp = self._kd_prev; dK = K - Kp; M = Vp.T @ dK @ Vp; m2 = float((M * M).sum()) + 1e-300
            off = math.sqrt(max(1.0 - float((M.diagonal() ** 2).sum()) / m2, 0.0))
            sub = [round(1.0 - float(((Vp[:, :k].T @ V[:, :k]) ** 2).sum()) / k, 6) for k in (8, 32, 128)]
            sub.append(round(1.0 - float(((Vp[:, 32:256].T @ V[:, 32:256]) ** 2).sum()) / 224, 6))      # the slow subspace: ranks 32-256
            self.kdlog.append([t, t - tp, round(self._lrsum - lp, 8), round(float(dK.norm() / Kp.norm()), 6), round(off, 5)] + sub + [float(ev[0])] + front)
        else:
            self.kdlog.append([t, 0, 0.0, None, None, None, None, None, None, float(ev[0])] + front)
        self._kd_prev = (K, V, t, self._lrsum)

    def _update_noisy(self, B, Z, beta, nrows=None):
        """_Basis.update with Wishart-shaped noise added to the batch estimate (see s_noise_rows)."""
        m = Z.shape[0]; c = 1.0 / (nrows or self.s_noise_rows) - 1.0 / m
        def noisy(F):
            if c <= 0: return F
            d = F.diagonal(dim1=-2, dim2=-1); var = c * (d[..., :, None] * d[..., None, :] + F * F)
            X = torch.randn(F.shape, device=F.device, generator=self._rg); G = (X + X.transpose(-1, -2)) / math.sqrt(2.0)
            G.diagonal(dim1=-2, dim2=-1).div_(math.sqrt(2.0))
            return F + G * var.sqrt()
        nb = B.nf * B.b; Zf = Z[:, :nb].reshape(m, B.nf, B.b)
        newF = noisy(torch.einsum('mkb,mkc->kbc', Zf, Zf) / m); newR = noisy(Z[:, nb:].T @ Z[:, nb:] / m) if B.rem else None
        if B.F is None: B.F, B.Fr = newF, newR
        else:
            B.F.mul_(beta).add_(newF, alpha=1 - beta)
            if B.rem: B.Fr.mul_(beta).add_(newR, alpha=1 - beta)

    @torch.no_grad()
    def _gsnr_stats(self, t, Gr):
        h = self.h; num = den = numv = 0.0; out = dict(t=t, layers=[])
        for l in range(self.L):
            z = self.cache['z'][l]; Bn = z.shape[0]
            with _fp32():
                d = self.S[l].cols_to(self._zg[l].float() * Bn); a = self.A[l].cols_to(self.cache['a'][l].float())
                mean = d.T @ a / Bn; m2 = (d * d).T @ (a * a) / Bn
            var = (m2 - mean * mean).clamp(min=0)
            tau = (1 - var / (Bn * mean * mean).clamp(min=1e-30)).clamp(0, 1)
            Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
            D = torch.where(live, torch.exp(self.u[l].float()) * torch.sign(self.C[l].float()), torch.zeros_like(mean))
            dk = D * mean; n_, d_ = float((tau * dk).sum()), float(dk.sum()); num += n_; den += d_
            ll = torch.log(lam.clamp(min=1e-300))[live]; sub = ll[torch.randperm(ll.numel(), device=ll.device)[:200000]]
            edges = torch.quantile(sub, torch.linspace(0.1, 0.9, 9, device=ll.device)); b = torch.bucketize(ll, edges)
            sig = (mean * mean - var / Bn)[live]; noi = (var / Bn)[live]; dkl = dk[live]
            pool = [[float(sig[b == i].sum()), float(noi[b == i].sum()), float(dkl[b == i].sum())] for i in range(10)]
            rec = dict(l=l, cos_mean_gr=float((mean * Gr[l].float()).sum() / (mean.norm() * Gr[l].float().norm() + 1e-30)), ratio_mean_gr=float(mean.norm() / (Gr[l].float().norm() + 1e-30)), pool=pool, est=n_ / d_ if d_ else None, tau_mean=float(tau[live].mean()), tau_med=float(tau[live].median()),
                       energy_lowtau=float((torch.exp(2 * self.u[l].float()) * (tau < 0.5))[live].sum() / torch.exp(2 * self.u[l].float())[live].sum()))
            if self._gv is not None:
                with _fp32(): gvr = self._to(l, self._gv[l].float())
                gv_d = float((gvr * D).sum()); numv += gv_d; rec['meas'] = gv_d / float((Gr[l].float() * D).sum())
                gvd = (gvr * D)[live]; rec['meas_pool'] = [float(gvd[b == i].sum()) for i in range(10)]
            out['layers'].append(rec)
        out['est'] = num / den if den else None
        if self._gv is not None: out['meas'] = numv / sum(float((Gr[l].float() * torch.where(self._lam(l)[0][:, None] * self._lam(l)[1][None, :] > 0, torch.exp(self.u[l].float()) * torch.sign(self.C[l].float()), torch.zeros_like(Gr[l]))).sum()) for l in range(self.L))
        self.nlog.append(out); self._gv = None

    @staticmethod
    def _spec(e):
        e = e.clamp(min=0).double(); s = float(e.sum()) + 1e-300; es = e.sort(descending=True)[0]; k = max(1, e.numel() // 100)
        return dict(top=float(es[0]), med=float(es[es.numel() // 2]), erank=round(s * s / (float((e * e).sum()) + 1e-300), 1), top1=round(float(es[:k].sum()) / s, 4))

    @torch.no_grad()
    def _full_stats(self, t, Gr, lr):
        h = self.h
        for l in range(self.L):
            Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
            with _fp32(): th = self._to(l, self.Wt[l].data.float()).abs()
            g = Gr[l].float(); C = self.C[l].float(); u = self.u[l].float(); c = h['u_clamp'] - 0.05
            ll = torch.log(lam.clamp(min=1e-300))[live]; sub = ll[torch.randperm(ll.numel(), device=ll.device)[:200000]]
            edges = torch.quantile(sub, torch.linspace(0.1, 0.9, 9, device=ll.device)); b = torch.bucketize(ll, edges)
            cols = dict(theta=th[live], grad=g.abs()[live], mom=C.abs()[live], u=u[live], up=(u[live] >= c).float(), low=(u[live] <= -c).float(),
                        agree=(torch.sign(g) == torch.sign(C)).float()[live], energy=torch.exp(2 * u[live]))
            dec = {k: [float(v[b == i].mean()) if bool((b == i).any()) else None for i in range(10)] for k, v in cols.items()}
            lam_l = lam[live]; dec['res_mom'] = [float((C.float()[live][b == i] ** 2 / lam_l[b == i].clamp(min=1e-300)).sum()) for i in range(10)]   # residual energy proxy c^2 = C^2 / lambda
            dec['res_grad'] = [float((g[live][b == i] ** 2 / lam_l[b == i].clamp(min=1e-300)).sum()) for i in range(10)]
            dec['loglam'] = [round(float(ll[b == i].mean()), 3) for i in range(10)]
            W = self.Wt[l].data[:, :-1].float(); G = self.Wt[l].grad[:, :-1].float() if self.Wt[l].grad is not None else None
            rec = dict(t=t, l=l, lr=float(lr), gamma=self._gamma(l, lr), S=self._spec(self.S[l].e) if self.S[l].e is not None else None, A=self._spec(self.A[l].e),
                       wnorm=float(W.norm()), cos_gw=float((G * W).sum() / (G.norm() * W.norm() + 1e-30)) if G is not None else None,
                       gnorm=float(G.norm()) if G is not None else None, dec=dec, loss=self.last_loss)
            self.flog.append(rec)

    def _rotate_tail(self, B, U0):
        """rotate B's eigenvectors below each block's median eigenvalue by a random orthogonal matrix; returns V = U0^T U_new."""
        U = B.U.clone(); e = B.e[:B.nf * B.b].view(B.nf, B.b).clone()
        for k in range(B.nf):
            idx = torch.nonzero(e[k] < e[k].median()).flatten()
            if idx.numel() < 2: continue
            R = torch.linalg.qr(torch.randn(idx.numel(), idx.numel(), device=U.device, generator=self._rg))[0]
            U[k][:, idx] = U[k][:, idx] @ R
        B.U = U; e = torch.einsum('kbc,kbd,kdc->kc', U, B.F, U).clamp(min=0).reshape(-1)
        B.e = torch.cat([e, B.e[B.nf * B.b:]]) if B.rem else e
        return U if U0 is None else torch.bmm(U0.transpose(1, 2), U)

    def _gamma(self, l, lr):
        wd, f = self.h['weight_decay'], lr / self.lr_max
        if self.decay_mode == 'hyper': return math.exp(self.lg[l])
        if self.decay_mode == 'sq': return wd * f * f
        if self.decay_mode == 'cut': return wd * f if (self.total_steps is None or self.t < self.decay_cut * self.total_steps) else 0.0
        if self.decay_mode == 'constcut': return wd if (self.total_steps is None or self.t < self.decay_cut * self.total_steps) else 0.0
        if self.decay_mode == 'linto': return wd * max(0.0, 1.0 - self.t / (self.decay_cut * self.total_steps)) if self.total_steps else wd * f
        if self.decay_mode in ('clamp', 'clampg', 'uq'): return self.rho[l] * f
        if self.decay_mode == 'const': return wd
        if self.decay_mode == 'floor': return wd * max(f, self.decay_floor)
        return wd * f

    @torch.no_grad()
    def decay_hyper(self, gh):
        """one hypergradient step on each layer's log decay from a held-out gradient gh (list per layer, [W | b] shaped)."""
        for l in range(self.L):
            gam = math.exp(self.lg[l])
            if self.hyper_trace:
                if self._Z[l] is None: continue
                s = -float((gh[l][:, :-1].float() * self._Z[l]).sum()) * gam
            else: s = float((gh[l][:, :-1].float() * self.Wt[l].data[:, :-1].float()).sum()) * gam
            self._hr[l] = s * s if self._hr[l] is None else 0.99 * self._hr[l] + 0.01 * s * s
            self.lg[l] = min(max(self.lg[l] + self.hyper_beta * s / (math.sqrt(self._hr[l]) + 1e-300), math.log(1e-5)), math.log(1e-1))

    def _slowmask(self, l, t):
        """live modes with lambda below the layer's median over live modes (threshold re-estimated every 50 steps)."""
        Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > self.h['reltol'] * float(lam.max())
        if self._lmed[l] is None or t % 50 == 0:
            v = lam[live]; v = v[torch.randperm(v.numel(), device=v.device)[:200000]]; self._lmed[l] = float(v.median())
        return live & (lam < self._lmed[l]), live

    def _lam(self, l):
        Se = self.S[l].e if self.mode != 'aonly' else torch.ones(self.Wt[l].shape[0], device=self.dev)
        return Se, self.A[l].e

    def _push(self, l, g):
        Se, Ae = self._lam(l)
        if Se is None or Ae is None: lam = torch.ones_like(g)
        else: lam = Se[:, None] * Ae[None, :]
        return torch.where(lam > self.h['reltol'] * float(lam.max()), torch.exp(self.u[l].float()) * torch.sign(self.C[l].float()), torch.zeros_like(g))

    def step(self, lr, out):
        h = self.h; L = self.L; self.t += 1; t = self.t
        G = [W.grad for W in self.Wt]
        # the loss's layer-output gradients, snapshotted BEFORE the probe's backward (a retained .grad accumulates the probe's too)
        self._zg = [z.grad.detach().clone() if (self.log_gsnr and t % self.gsnr_every == 0 and z.grad is not None) else None for z in self.cache['z']] if self.log_gsnr else None
        if self.decay_mode == 'hyper' and self.hyper_src == 'train' and t > 1 and t % self.hyper_every == 0: self.decay_hyper(G)
        if (t - 1) % max(1, h['stats_every']) == 0:                       # statistics
            gz = None
            if self.mode == 'probe':
                m_ = out.shape[0]; pr = self.rows_late if (self.phase_t is not None and t >= self.phase_t and self.rows_late is not None) else self.probe_rows
                k = pr if 0 < pr < m_ else m_
                kp = k if self.probe_layers == 'all' else m_                  # per-layer subsampling needs every row's probe
                with torch.enable_grad():
                    gz = torch.autograd.grad((out[:kp] * self.draw_probe((kp, out.shape[1]))).sum(), self.cache['z'])
                sel = lambda l: self.probe_layers == 'all' or (self.probe_layers == 'last') == (l == L - 1)
                gz = [g[:k] if sel(l) else g for l, g in enumerate(gz)]
                if self.s_rw_rows and self.s_rw_rows < m_:
                    v2 = m_ / self.s_rw_rows - 1.0; w = torch._standard_gamma(torch.full((m_,), 1.0 / v2, device=out.device)) * v2
                    gz = [g * w[:g.shape[0], None].sqrt() for g in gz]
                if self.out_identity: gz = list(gz); gz[L - 1] = None
                if self.s_lag:                                                # the first step seeds S from its own batch (nothing earlier exists)
                    cur = [g.detach().clone() if g is not None else None for g in gz]; gz = self._gz_prev if self._gz_prev is not None else cur; self._gz_prev = cur
            elif self.mode == 'fused': gz = self._gz
            elif self.mode == 'emp': gz = [z.grad * z.shape[0] for z in self.cache['z']]
            elif self.mode == 'severy' and (t - 1) % max(1, self.s_every) == 0:
                with torch.enable_grad():
                    gz = torch.autograd.grad((out * self.draw_probe(out.shape)).sum(), self.cache['z'])
            elif self.mode == 'kfra':
                with torch.no_grad():
                    for l in range(L - 1):
                        b = _gelu_d(self.cache['z'][l].detach().float()); m_, q_ = b.mean(0), (b * b).mean(0)
                        if self.bm[l] is None: self.bm[l], self.bq[l] = m_, q_
                        else: self.bm[l].mul_(h['beta_stats']).add_(m_, alpha=1 - h['beta_stats']); self.bq[l].mul_(h['beta_stats']).add_(q_, alpha=1 - h['beta_stats'])
                if (t - 1) % max(1, self.kfra_every) == 0: self._kfra()
            with torch.no_grad(), _fp32():
                for l in range(L):
                    if self.mode == 'gradfac':
                        Gf = G[l].float(); self.A[l].update(Gf, h['beta_stats']); self.S[l].update(Gf.T.contiguous(), h['beta_stats'])
                        continue
                    self.A[l].update(self.cache['a'][l].float(), h['beta_stats'])
                    if gz is not None and gz[l] is None:
                        if self.S[l].F is None:
                            B_ = self.S[l]; B_.F = torch.eye(B_.b, device=self.dev).expand(B_.nf, B_.b, B_.b).clone(); B_.Fr = torch.eye(B_.rem, device=self.dev) if B_.rem else None
                    elif gz is not None:
                        bS = self.s_beta if self.s_beta is not None else h['beta_stats']
                        nz = self.noise_late if (self.phase_t is not None and t >= self.phase_t and self.noise_late is not None) else self.s_noise_rows
                        if nz: self._update_noisy(self.S[l], gz[l].detach().float(), bS, nz)
                        else: self.S[l].update(gz[l].detach().float(), bS)
        with torch.no_grad():
            with _fp32(): Gr = [self._to(l, G[l]) for l in range(L)]
            due = [l for l in range(L) if t >= self.next_ref[l]]
            for l in due:
                if self.A[l].F is None or (self.mode != 'aonly' and self.S[l].F is None): continue
                Se0, Ae0 = self._lam(l); old_ok = Se0 is not None and Ae0 is not None
                if self.log_refresh:
                    with _fp32():
                        offs = [('A', self._offshare(self.A[l]))] + ([('S', self._offshare(self.S[l]))] if self.mode != 'aonly' else [])
                if old_ok: gd_old = float((Gr[l] * self._push(l, Gr[l])).sum())
                with _fp32():
                    VA = self.A[l].refresh(h['eig_iters'])
                    if self.mode != 'aonly':
                        SU0 = self.S[l].U
                        VS = self.S[l].refresh(h['eig_iters'])
                        if self.tail_rot: VS = (self._rotate_tail(self.S[l], SU0), VS[1])
                        tr = lambda T, sq=False: self.A[l].transport(self.S[l].transport(T, VS, 'L', sq), VA, 'R', sq)
                        self.hv[l] = (self.S[l].transport(self.hv[l][0][:, None], VS, 'L', True)[:, 0], self.A[l].transport(self.hv[l][1][None, :], VA, 'R', True)[0])
                    else:
                        tr = lambda T, sq=False: self.A[l].transport(T, VA, 'R', sq)
                        self.hv[l] = (self.hv[l][0], self.A[l].transport(self.hv[l][1][None, :], VA, 'R', True)[0])
                    self.C[l] = tr(self.C[l].float()).to(self.C[l].dtype)
                    if self._ms[l] is not None: self._ms[l] = tr(self._ms[l])
                    self.u[l] = tr(self.u[l].float(), True).to(self.u[l].dtype)
                    if self.u_smooth > 0 and self.mode != 'aonly':
                        B_ = self.S[l]; nb = B_.nf * B_.b; uf = self.u[l].float(); blk = uf[:nb].view(B_.nf, B_.b, -1)
                        blk.mul_(1 - self.u_smooth).add_(blk.mean(1, keepdim=True), alpha=self.u_smooth); self.u[l] = uf.to(self.u[l].dtype)
                    Gr[l] = self._to(l, G[l])
                self.has_prev[l] = False
                if old_ok and h['adapt_refresh'] > 0:
                    gd_new = float((Gr[l] * self._push(l, Gr[l])).sum()); e_ = abs(gd_new - gd_old) / max(abs(gd_new), 1e-300)
                    if math.isfinite(e_):
                        self.period[l] = int(min(max(self.period[l] * min(max(h['adapt_refresh'] / max(e_, 1e-12), 0.5), 2.0), h['refresh_min']), 1000))
                if self.log_refresh:
                    for side, o in offs:
                        if o is not None: self.rlog.append([t, l, side, round(o, 6), t - self._last[l], self.period[l]])
                    self._last[l] = t
                if self.switch is not None and t >= self.switch[0]: self.period[l] = self.switch[1]
                self.next_ref[l] = t + self.period[l]
            if self.switch is not None and t == self.switch[0]:
                for l in range(L): self.period[l] = self.switch[1]; self.next_ref[l] = min(self.next_ref[l], t + self.switch[1])
            self._lr_t.fill_(float(lr))
            if self.dswitch is not None and t == self.dswitch[0]: self.h['weight_decay'] = self.dswitch[1]
            if self.log_gsnr and t % self.gsnr_every == 0 and self._zg is not None and self._zg[0] is not None:
                self._gsnr_stats(t, Gr)
            if self.log_full is not None and (t % 100 == 0 or (self.log_full[0] <= t <= self.log_full[1] and t % 10 == 0)):
                self._full_stats(t, Gr, lr)
            if self.log_uq and t % 25 == 0:
                for l in range(L):
                    Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
                    uf = self.u[l].float()[live]; uf = uf[torch.randperm(uf.numel(), device=uf.device)[:1000000]]
                    q = torch.quantile(uf, torch.tensor([0.5, 0.9, 0.99, 0.999], device=uf.device))
                    self.qlog.append([t, l] + [round(float(x), 4) for x in q] + [float(self.Wt[l].data[:, :-1].norm())])
            if self.decay_mode == 'uq' and t % 50 == 0 and self.total_steps and self.uq_from * self.total_steps <= t <= self.uq_to * self.total_steps:
                qs = []
                for l in (range(L) if self.uq_layer < 0 else [self.uq_layer]):
                    Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
                    uf = self.u[l].float()[live]; uf = uf[torch.randperm(uf.numel(), device=uf.device)[:1000000]]
                    qs.append(float(torch.quantile(uf, 0.999)))
                q = max(qs); d = min(max(self.uq_gain * (self.uq_target - q), -self.uq_gain), self.uq_gain)
                r = min(max(self.rho[0] * math.exp(d), 1e-4), 1.0); self.rho = [r] * L; self.clog.append([t, -1, round(q, 4), r])
            if self.decay_mode == 'clampg' and t % 50 == 0:
                nu = nl = 0
                for l in range(L):
                    Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
                    nu += int((self.u[l].float()[live] >= h['u_clamp'] - 0.05).sum()); nl += int(live.sum())
                fu = nu / max(nl, 1); r = min(max(self.rho[0] * math.exp(self.clamp_rate if fu < self.clamp_target else -self.clamp_rate), 1e-4), 1.0)
                self.rho = [r] * L; self.clog.append([t, -1, round(fu, 6), r])
            if self.decay_mode == 'clamp' and t % 50 == 0:
                for l in range(L):
                    Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
                    fu = float((self.u[l].float()[live] >= h['u_clamp'] - 0.05).float().mean())
                    self.rho[l] = min(max(self.rho[l] * math.exp(self.clamp_rate if fu < self.clamp_target else -self.clamp_rate), 1e-4), 1.0)
                    self.clog.append([t, l, round(fu, 6), self.rho[l]])
            if self.log_gstar:
                for l in range(L):
                    sg = torch.sign(Gr[l].float()); self._ms[l] = sg.clone() if self._ms[l] is None else self._ms[l].mul_(0.98).add_(sg, alpha=0.02)
                    if t % 100 == 0:
                        Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
                        with _fp32(): th = self._to(l, self.Wt[l].data.float()).abs()
                        m = self._ms[l].abs().clamp(max=0.999); band = live & (m > 0.516) & (m < 0.838)        # s in [0.7, 1.4]
                        w = torch.exp(self.u[l].float())
                        if int(band.sum()) > 10:
                            r = (w * float(lr) * 0.6827 / th.clamp(min=1e-12))[band]
                            q = torch.quantile(r[torch.randperm(r.numel(), device=r.device)[:200000]], torch.tensor([0.25, 0.5, 0.75], device=r.device))
                            self.glog.append([t, l, float(q[1]), float(q[0]), float(q[2]), round(float(band.float().sum() / live.float().sum()), 4),
                                              self._gamma(l, lr), float(w[band].median()), float(th[band].median())])
            if self.log_sat and t % 25 == 0:
                for l in range(L):
                    Se, Ae = self._lam(l); lam = Se[:, None] * Ae[None, :]; live = lam > h['reltol'] * float(lam.max())
                    agree = float(((torch.sign(Gr[l]) == torch.sign(self.C[l].float())) & live).sum() / live.sum().clamp(min=1))
                    uf = self.u[l].float()[live]; c = h['u_clamp'] - 0.05
                    self.slog.append([t, l, round(agree, 4), round(float((uf <= -c).float().mean()), 4), round(float((uf >= c).float().mean()), 4)])
            for l in range(L):
                Se, Ae = self._lam(l)
                D = _update_c(Gr[l], self.C[l], self.u[l], self.hv[l][0], self.hv[l][1], self.has_prev[l], Se, Ae,
                              self._lr_t, 2.0 / self.nout, h['b1'], h['beta_u'], h['u_clamp'], h['reltol'])
                self.has_prev[l] = True
                if self.slow_hold > 0 and self.total_steps and t < self.slow_hold * self.total_steps:
                    sm, _ = self._slowmask(l, t); D = torch.where(sm, torch.zeros_like(D), D)
                with _fp32():
                    dW = lr * self._from(l, D)
                    if l in self.angular_layers:
                        r = float(self.Wt[l].data.float().pow(2).mean().sqrt())
                        if self._rms0[l] is None: self._rms0[l] = r
                        dW = dW * (r / self._rms0[l])
                    self.Wt[l].data.sub_(dW)
                if self.log_explore:
                    if t % 25 == 24: self._dw1[l] = dW.clone()
                    if t % 25 == 0:
                        cs = lambda a_, b_: float((a_ * b_).sum() / (a_.norm() * b_.norm() + 1e-30)) if b_ is not None else None
                        self.elog.append([t, l, cs(dW, self._dw1[l]), cs(dW, self._dw25[l])]); self._dw25[l] = dW.clone()
            for l in range(L):
                gam = self._gamma(l, lr)
                if self.decay_layers is not None and l not in self.decay_layers: gam = 0.0
                if self.anchor_rho is not None:
                    Wd = self.Wt[l].data
                    if self._anchor[l] is None: self._anchor[l] = Wd.float().clone()
                    self._anchor[l].mul_(1.0 - self.anchor_rho).add_(Wd.float(), alpha=self.anchor_rho)
                    if gam > 0: Wd[:, :-1].sub_(gam * (Wd[:, :-1].float() - self._anchor[l][:, :-1]).to(Wd.dtype))
                elif gam > 0 and self.decay_sel == 'all': self.Wt[l].data[:, :-1].mul_(1.0 - gam)
                elif gam > 0:
                    sm, live = self._slowmask(l, t); sel = sm if self.decay_sel == 'slow' else (live & ~sm)
                    with _fp32():
                        X = self._to(l, self.Wt[l].data.float()); self.Wt[l].data.sub_(self._from(l, torch.where(sel, X * gam, torch.zeros_like(X))))
                if l in self.norm_sched:
                    ts_, ns_ = self.norm_sched[l]; import bisect; i_ = min(max(bisect.bisect_left(ts_, t), 1), len(ts_) - 1)
                    w_ = (t - ts_[i_ - 1]) / max(ts_[i_] - ts_[i_ - 1], 1); target = ns_[i_ - 1] + min(max(w_, 0.0), 1.0) * (ns_[i_] - ns_[i_ - 1])
                    Wp = self.Wt[l].data[:, :-1]; Wp.mul_(target / float(Wp.norm()))
                if self.fixnorm and l < L - 1:
                    if self._norm0[l] is None: self._norm0[l] = float(self.Wt[l].data.norm())
                    self.Wt[l].data.mul_(self._norm0[l] / float(self.Wt[l].data.norm()))
                if self.decay_mode == 'hyper' and self.hyper_trace:
                    Wl = self.Wt[l].data[:, :-1].float()
                    self._Z[l] = -Wl.clone() if self._Z[l] is None else self._Z[l].mul_(1.0 - gam).sub_(Wl)
                if t % 50 == 0: self.dlog.append([t, l, gam])
            self._lrsum += float(lr)
            if self.kdrift_every and (t == 1 or t % self.kdrift_every == 0): self._kdrift(t)
