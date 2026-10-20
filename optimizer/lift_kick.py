"""TEST (2026-10-19, KALMAN_PLAN.md 4e): a first-order lift kick added to SOAP (or SOAP + Kalman) every R steps.
On the first CB pairs of the step batch: residual r = f - y, gradient g = (2/N) J^T r. With --lift_filt the residual is filtered
continuously, rf = r - K r / lambda_top (K r = J g; lambda_top of G by a cold power iteration of PIT products), gf = (2/N) J^T rf.
The kick direction is the steepest ascent of the kernel along the (filtered) residual, B_w gw with B_w = the Hessian of (2/N) <w, f>
(w held fixed; one double-backward product), preconditioned by the optimizer's own P = lr Q diag(1/(sqrt v + eps)) Q^T, and scaled
to ETA x the whitened length of the optimizer's current step (lr Q (m / (sqrt v + eps)) Q^T). No optimizer state is kept or changed.
Logs one 'lift' row per kick. Static check of the direction on stored checkpoints: lift_check.py."""
import math, time
import torch
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class LiftKick:
    def __init__(self, net, opt, emit, every=25, eta=0.3, filt=True, cb=32, cs=8, pit=10, start=0):
        self.net, self.opt, self.emit = net, opt, emit
        self.every, self.eta, self.filt, self.cb, self.cs, self.pit, self.start = every, eta, filt, cb, cs, pit, start
        self.P = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]; self.n = sum(p.numel() for p in self.P)
        self.grp = {id(p): g for g in opt.param_groups for p in g['params']}

    def flat(self, xs): return torch.cat([x.reshape(-1).float() for x in xs])
    def unflat(self, v):
        out, i = [], 0
        for p in self.P: k = p.numel(); out.append(v[i:i + k].view_as(p)); i += k
        return out

    def _pre(self, v, e):     # P^e v with the optimizer's live state (e = 1, 0.5, -0.5); zero where SOAP has no state yet
        out = []
        for p, x in zip(self.P, self.unflat(v)):
            s = self.opt.state.get(p, {}); g = self.grp[id(p)]
            if 'exp_avg_sq' not in s or 'Q' not in s: out.append(torch.zeros_like(x)); continue
            md, mpd = g.get('merge_dims', False), g.get('max_precond_dim', 10000)
            y = self.opt.project(x, s, merge_dims=md, max_precond_dim=mpd)
            y = y * (s['exp_avg_sq'].float().reshape(y.shape).sqrt() + g['eps']) ** (-e)
            out.append(g['lr'] ** e * self.opt.project_back(y, s, merge_dims=md, max_precond_dim=mpd).reshape(x.shape))
        return self.flat(out)

    def _step_len(self):      # whitened length of the optimizer's current step, |P^-1/2 lr Q (m / (sqrt v + eps)) Q^T|
        out = []
        for p in self.P:
            s = self.opt.state.get(p, {}); g = self.grp[id(p)]
            if 'exp_avg' not in s or 'Q' not in s: out.append(torch.zeros_like(p, dtype=torch.float32)); continue
            md, mpd = g.get('merge_dims', False), g.get('max_precond_dim', 10000)
            m = s['exp_avg'].float()
            out.append(g['lr'] * self.opt.project_back(m / (s['exp_avg_sq'].float().sqrt() + g['eps']), s, merge_dims=md, max_precond_dim=mpd).reshape(p.shape))
        return float(self._pre(self.flat(out), -0.5).norm())

    def _chunks(self, X): return [(c, X[c:c + self.cs]) for c in range(0, len(X), self.cs)]
    def _JT(self, X, u):
        out = torch.zeros(self.n, device=X.device)
        for c, Xc in self._chunks(X):
            with torch.enable_grad():
                f = self.net(Xc); gr = torch.autograd.grad(f, self.P, grad_outputs=u[c:c + self.cs], allow_unused=True)
            out += self.flat([torch.zeros_like(q) if gg is None else gg for gg, q in zip(gr, self.P)])
        return out
    def _Jv(self, X, v):
        V = tuple(self.unflat(v)); w = tuple(p.detach() for p in self.P)
        outs = []
        with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
            for _, Xc in self._chunks(X):
                outs.append(jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (Xc,)), w, V)[1])
        return torch.cat(outs)
    def _Bv(self, X, wt, v, N):
        out = torch.zeros(self.n, device=X.device); V = self.unflat(v)
        for c, Xc in self._chunks(X):
            with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
                f = self.net(Xc); s = (2 / N) * (wt[c:c + self.cs] * f).sum()
                gr = torch.autograd.grad(s, self.P, create_graph=True, allow_unused=True)
                d = sum((gg * vv).sum() for gg, vv in zip(gr, V) if gg is not None)
                h = torch.autograd.grad(d, self.P, allow_unused=True)
            out += self.flat([torch.zeros_like(q) if hh is None else hh.detach() for hh, q in zip(h, self.P)])
        return out

    @torch.no_grad()
    def after_step(self, xb, yb, step):
        if step <= self.start or step % self.every: return
        if min(g['lr'] for g in self.opt.param_groups) <= 0: return   # end of a decay to 0: P^-1/2 undefined, nothing to scale against
        keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        try:
            t0 = time.time(); X, Y = xb[:self.cb], yb[:self.cb]
            r = torch.cat([self.net(Xc) for _, Xc in self._chunks(X)]) - Y; N = r.numel()
            g = (2 / N) * self._JT(X, r); lam = float('nan'); w, gw = r, g
            if self.filt:
                v = torch.randn(self.n, device=X.device); v /= v.norm(); lam = 0.0
                for _ in range(self.pit):
                    y = (2 / N) * self._JT(X, self._Jv(X, v)); lam = float(v @ y); v = y / y.norm()
                w = r - self._Jv(X, g) / lam; gw = (2 / N) * self._JT(X, w)
            d = self._pre(self._Bv(X, w, gw, N), 1.0)
            L = self._step_len(); dn = float(self._pre(d, -0.5).norm())
            if L > 0 and dn > 0:
                delta = self.unflat(d * (self.eta * L / dn))
                for p, dd in zip(self.P, delta): p.add_(dd.to(p.dtype))
            self.emit('lift', dict(step_len=L, lam=lam, filt_share=float(w.norm() / r.norm()), secs=time.time() - t0), step)
        finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep
