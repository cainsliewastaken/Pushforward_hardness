"""TEST (2026-10-20; paper/notes/RKHS_FIBER.md 10.2): a main phase driven by the held rough error F_gamma instead of the loss.

Objects (LIFT_OBJECTIVE.md (2); probe batch of NB pairs, N outputs, r = f - y, K = (2/N) J J^T):
    E_gamma = gamma (K + gamma)^-1 r,   a = gamma (K + gamma)^-2 r         (both from one Lanczos of MS steps on K started from r),
    grad F_gamma = ERROR PART + LIFT PART,
    ERROR PART = (2/N) gamma J^T a,
    LIFT PART  = -(2/N)^2 [ M_a J^T E_gamma + M_{E_gamma} J^T a ],   M_u v = grad_theta <grad_theta <u, f>, v>  (one double backward each).
PART selects what drives: 'full' = grad F_gamma, 'lift' = the lift part alone (the population-level component: cos 0.90 between
64-pair batches against 0.58 for the error part, RKHS_FIBER 10.3), 'err' = the error part alone.
Every EVERY steps, on a FRESH probe batch drawn from the training stream, the chosen part is computed and folded into an EMA,
    m <- beta m + (1 - beta) grad F_gamma     (m = grad F_gamma at the first refresh),
the estimator of the population-level gradient of F_gamma (the batch-specific part averages out, STABLE_PER_MODE 13.3; RKHS_FIBER 10.1).
MODE 'step' (default): after the optimizer's own step, a plain step  theta <- theta - (mu TDRIVE / EVERY) m / |m|, i.e. a displacement of
mu x TDRIVE along -m_hat per refresh interval in equal per-step pieces (the optimizer's state is untouched). Scale-matching to the
optimizer's own step length L (the first version) overshoots the direction's radius by 10-100x and diverges (smoke, 2026-10-20); L is logged. MODE 'mix': the
clipped loss gradient g_c in p.grad is replaced by (1 - mu) g_c + mu (|g_c| / |m|) m before the step (REJECTED in the smoke of 2026-10-20:
SOAP's second-moment normalisation, built from the loss gradient's history, amplifies the foreign direction and the run diverges at
mu = 0.1 within 30 steps; kept for the record). CHECK (per refresh, optional): F_gamma at theta - t m_hat for t = TCHK, against the
first-order prediction F_gamma - t |grad F_gamma| cos(m, grad F_gamma); logged as 'fgamma_check'. gamma = GAMMA_REL x the top Ritz value of K on the probe batch.
Logged per refresh ('fgamma'): F_gamma = |E_gamma|^2 / N, the slow share |E_gamma|^2 / |r|^2, the top, the leverage of e = E_gamma / |E_gamma|,
the norms of the error and lift parts and their cosine, cos(grad F_gamma, previous grad F_gamma) (the consistency across probe batches
that the EMA relies on), cos(m, g_c), seconds. Per LOG steps ('fgamma_mix'): the step lengths. Every SCORE_EVERY steps ('fgamma_score'): F_gamma, the slow share, the loss and the
leverage of e on a FIXED probe set of SCORE_NB pairs drawn once (the yardstick that does not rotate with the refresh batches).
No optimizer state is read or changed; the module keeps one parameter vector (m)."""
import math, time
import numpy as np, torch
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class FGammaDrive:
    def __init__(self, net, emit, draw, every=50, mu=1.0, beta=0.9, gamma_rel=1e-3, nb=16, ms=32, cs=8, csm=4, start=0, log=50, mode='step', check=0, tchk=0.02, filt=0, tdrive=0.02, part='full', score_every=0, score_nb=64, apply='pieces', ema2=0, beta_err=0.5, beta_lift=0.95):
        self.net, self.emit, self.draw = net, emit, draw
        self.every, self.mu, self.beta, self.gamma_rel, self.nb, self.ms, self.cs, self.csm, self.start, self.logk = every, mu, beta, gamma_rel, nb, ms, cs, csm, start, log
        self.P = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]; self.n = sum(p.numel() for p in self.P)
        self.mode, self.check, self.tchk, self.filt, self.tdrive, self.part = mode, check, tchk, filt, tdrive, part
        self.score_every, self.score_nb, self.score_set, self.apply = score_every, score_nb, None, apply
        self.ema2, self.beta_err, self.beta_lift = ema2, beta_err, beta_lift; self.m_err = None; self.m_lift = None; self.m_prev = None; self.ml_prev = None; self.me_prev = None
        self.m = None; self.gF_prev = None; self.t = 0; self.nref = 0; self.w_before = None

    def flat(self, xs): return torch.cat([x.reshape(-1).float() for x in xs])
    def unflat(self, v):
        out, i = [], 0
        for p in self.P: k = p.numel(); out.append(v[i:i + k].view_as(p)); i += k
        return out
    def _chunks(self, X, cs): return [(c, X[c:c + cs]) for c in range(0, len(X), cs)]

    def _fwd(self, X):
        with torch.no_grad(): return torch.cat([self.net(Xc).flatten() for _, Xc in self._chunks(X, self.cs)])
    def _JT(self, X, u):                                            # J^T u, u a flat output vector in _fwd's order
        out = torch.zeros(self.n, device=X.device); i = 0
        for _, Xc in self._chunks(X, self.cs):
            with torch.enable_grad():
                f = self.net(Xc); k = f.numel(); gr = torch.autograd.grad(f, self.P, grad_outputs=u[i:i + k].view_as(f), allow_unused=True); i += k
            out += self.flat([torch.zeros_like(q) if gg is None else gg for gg, q in zip(gr, self.P)])
        return out
    def _Jv(self, X, v):                                            # J v, flat
        V = tuple(self.unflat(v)); w = tuple(p.detach() for p in self.P); outs = []
        with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
            for _, Xc in self._chunks(X, self.cs):
                outs.append(jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (Xc,)), w, V)[1].detach().flatten())
        return torch.cat(outs)
    def _Mv(self, X, u, v):                                         # M_u v = grad <grad <u, f>, v>, u a flat output vector
        V = self.unflat(v); out = torch.zeros(self.n, device=X.device); i = 0
        for _, Xc in self._chunks(X, self.csm):
            with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
                f = self.net(Xc); k = f.numel(); h = (f.flatten() * u[i:i + k]).sum(); i += k
                gh = torch.autograd.grad(h, self.P, create_graph=True, allow_unused=True)
                dot = sum((x * y).sum() for x, y in zip(gh, V) if x is not None)
                hv = torch.autograd.grad(dot, self.P, allow_unused=True)
            out += self.flat([torch.zeros_like(q) if x is None else x.detach() for x, q in zip(hv, self.P)])
        return out

    def _lanczos(self, X, r, N):                                    # output-space Lanczos on K = (2/N) J J^T from r, full reorthogonalisation
        m = self.ms; Q = torch.zeros(m + 1, r.numel(), device=r.device); b0 = float(r.norm()); Q[0] = r / b0; al, be = [], []
        for j in range(m):
            w = (2 / N) * self._Jv(X, self._JT(X, Q[j])); al.append(float(w @ Q[j]))
            for _ in range(2): w = w - Q[:j + 1].T @ (Q[:j + 1] @ w)
            be.append(float(w.norm())); Q[j + 1] = w / max(be[-1], 1e-30)
        T = np.diag(al) + np.diag(be[:-1], 1) + np.diag(be[:-1], -1); th, S = np.linalg.eigh(T)
        def fK(weights):                                            # sum_j weights(theta_j) <v_j, r> v_j, i.e. f(K) r in the Krylov space
            c = S @ (weights * S[0]); return b0 * (torch.from_numpy(c).float().to(r.device) @ Q[:m])
        return th, fK

    @torch.no_grad()
    def refresh(self, step):
        keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        try:
            t0 = time.time(); X, Y = self.draw(self.nb); X = X.to(self.P[0].device, non_blocking=True); Y = Y.to(self.P[0].device, non_blocking=True)
            r = self._fwd(X) - Y.flatten(); N = r.numel()
            th, fK = self._lanczos(X, r, N); top = float(th.max()); gam = self.gamma_rel * top
            Eg = fK(gam / (th + gam)); a = fK(gam / (th + gam) ** 2)
            self._last = (X, Y, gam)
            JTEg = self._JT(X, Eg); JTa = self._JT(X, a)
            err = (2 / N) * gam * JTa
            lift = -(2 / N) ** 2 * (self._Mv(X, a, JTEg) + self._Mv(X, Eg, JTa))
            gF = (err + lift) if self.part == 'full' else (lift if self.part == 'lift' else err); filt_rec = {}   # PART: which part of grad F_gamma drives
            if self.filt:                                           # FILTER: remove the fast part (modes above gamma) of the drive's output change,
                u = self._Jv(X, gF); thu, fKu = self._lanczos(X, u, N)   # least norm: gF <- gF - (2/N) J^T K^+ P_{>gamma} J gF (Ritz filter from u)
                corr = (2 / N) * self._JT(X, fKu(np.where(thu > gam, 1.0 / np.maximum(thu, 1e-30), 0.0)))
                gF_f = gF - corr; u_f = self._Jv(X, gF_f)
                filt_rec = dict(filt_norm_ratio=float(gF_f.norm() / gF.norm()), filt_cos=float(gF_f @ gF) / float(gF_f.norm() * gF.norm()),
                                out_change_ratio=float(u_f.norm() / u.norm()), fast_share_before=float(sum(((thu > gam) * (fKu(np.ones_like(thu)) * 0 + 1)).tolist()[:0]) if False else float('nan')))
                gF = gF_f
            nEg = float(Eg.norm()); ell2 = (2 / N) * float(JTEg @ JTEg) / max(nEg ** 2, 1e-30)
            cos_prev = float(gF @ self.gF_prev) / float(gF.norm() * self.gF_prev.norm()) if self.gF_prev is not None else float('nan'); self.gF_prev = gF.clone()
            cosf = lambda x, y: (float(x @ y) / float(x.norm() * y.norm())) if (x is not None and y is not None and float(x.norm()) > 0 and float(y.norm()) > 0) else float('nan')
            if self.ema2:                                            # TWO EMAs: the error part with a short memory (tracks the current slow residual),
                self.m_err = err.clone() if self.m_err is None else self.beta_err * self.m_err + (1 - self.beta_err) * err      # the lift part with a long one
                self.m_lift = lift.clone() if self.m_lift is None else self.beta_lift * self.m_lift + (1 - self.beta_lift) * lift   # (its population direction is
                m_new = self.m_err + self.m_lift                      # consistent; the aim is nudges aligned across cycles so that their survivors add, Theorem 12)
                ema_rec = dict(cos_mlift_prev=cosf(self.m_lift, self.ml_prev), cos_merr_prev=cosf(self.m_err, self.me_prev), cos_mlift_lift=cosf(self.m_lift, lift), norm_m_err=float(self.m_err.norm()), norm_m_lift=float(self.m_lift.norm()))
                self.ml_prev = self.m_lift.clone(); self.me_prev = self.m_err.clone()
            else:
                m_new = gF.clone() if self.m is None else self.beta * self.m + (1 - self.beta) * gF; ema_rec = {}
            ema_rec['cos_m_prev'] = cosf(m_new, self.m_prev); ema_rec['cos_m_gF'] = cosf(m_new, gF); self.m_prev = m_new.clone(); self.m = m_new; self.nref += 1
            if self.check:                                          # directional check: F_gamma at theta - t m_hat against the first-order prediction
                w0 = self.flat([p.detach() for p in self.P]); mh = self.m / self.m.norm(); t = self.tchk
                self._set(w0 - t * mh); r1 = self._fwd(X) - Y.flatten(); th1, fK1 = self._lanczos(X, r1, N); Eg1 = fK1(gam / (th1 + gam)); self._set(w0)
                F0, F1 = nEg ** 2 / N, float(Eg1 @ Eg1) / N; pred = F0 - t * float(gF.norm()) * float(gF @ mh) / float(gF.norm())
                self.emit('fgamma_check', dict(t=t, F_before=F0, F_after=F1, F_predicted=pred, dF_real=F1 - F0, dF_pred=pred - F0, loss_probe_before=float(r @ r) / N, loss_probe_after=float(r1 @ r1) / N,
                                               exchange=(float(r1 @ r1) - float(r @ r)) / N / (F1 - F0) if F1 != F0 else float('nan')), step)
            self.emit('fgamma', dict(F_gamma=nEg ** 2 / N, slow_share=nEg ** 2 / float(r @ r), top=top, gamma=gam, ell2=ell2, loss_probe=float(r @ r) / N,
                                     norm_err=float(err.norm()), norm_lift=float(lift.norm()), cos_err_lift=float(err @ lift) / float(err.norm() * lift.norm()),
                                     cos_gF_prev=cos_prev, norm_m=float(self.m.norm()), refreshes=self.nref, secs=time.time() - t0, **filt_rec, **ema_rec), step)
        finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep

    def _set(self, w):
        i = 0
        for p in self.P: k = p.numel(); p.copy_(w[i:i + k].view_as(p).to(p.dtype)); i += k

    @torch.no_grad()
    def score(self, step):                                          # F_gamma, slow share and leverage on a FIXED probe set (drawn once, kept on the CPU)
        keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        try:
            t0 = time.time()
            if self.score_set is None: X, Y = self.draw(self.score_nb); self.score_set = (X.cpu().clone(), Y.cpu().clone())
            X, Y = self.score_set; X = X.to(self.P[0].device); Y = Y.to(self.P[0].device)
            r = self._fwd(X) - Y.flatten(); N = r.numel(); th, fK = self._lanczos(X, r, N); top = float(th.max()); gam = self.gamma_rel * top
            Eg = fK(gam / (th + gam)); nEg = float(Eg.norm()); JTEg = self._JT(X, Eg)
            self.emit('fgamma_score', dict(F_gamma=nEg ** 2 / N, slow_share=nEg ** 2 / float(r @ r), loss_probe=float(r @ r) / N, top=top, ell2=(2 / N) * float(JTEg @ JTEg) / max(nEg ** 2, 1e-30), secs=time.time() - t0), step)
        finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep

    @torch.no_grad()
    def before(self, step):                                         # p.grad holds the clipped loss gradient; called just before opt.step()
        if self.score_every and (step - self.start) % self.score_every == 0: self.score(step)
        if step < self.start: return
        if (step - self.start) % self.every == 0: self.refresh(step)
        if self.mode == 'step': self.w_before = self.flat([p.detach() for p in self.P]); return
        if self.m is None or self.mu <= 0: return
        gc = self.flat([(p.grad if p.grad is not None else torch.zeros_like(p)) for p in self.P]); ng, nm = float(gc.norm()), float(self.m.norm())
        if nm <= 0: return
        d = (1 - self.mu) * gc + self.mu * (ng / nm) * self.m; i = 0
        for p in self.P:
            k = p.numel()
            if p.grad is not None: p.grad.copy_(d[i:i + k].view_as(p).to(p.grad.dtype))
            i += k
        self.t += 1
        if self.t % self.logk == 0: self.emit('fgamma_mix', dict(norm_gc=ng, norm_m=nm, cos_gc_m=float(gc @ self.m) / (ng * nm), mu=self.mu), step)

    @torch.no_grad()
    def after(self, step):                                          # mode 'step': theta <- theta - mu L m_hat, L = |the optimizer step just taken|
        if self.mode != 'step' or self.m is None or self.mu <= 0 or self.w_before is None or step < self.start: return
        w = self.flat([p.detach() for p in self.P]); L = float((w - self.w_before).norm()); nm = float(self.m.norm())
        if nm <= 0: return
        if self.apply == 'once':                                      # one nudge of mu x tdrive at the refresh step, nothing in between
            if (step - self.start) % self.every != 0: return
            tstep = self.mu * self.tdrive
        else: tstep = self.mu * self.tdrive / self.every                # the drive moves theta by mu x tdrive along -m_hat per refresh interval, in equal pieces
        self._set(w - (tstep / nm) * self.m); self.t += 1
        if self.t % self.logk == 0: self.emit('fgamma_mix', dict(soap_step_len=L, drive_step_len=tstep, norm_m=nm, cos_step_m=float((w - self.w_before) @ self.m) / max(L * nm, 1e-30), mu=self.mu, mode='step'), step)
