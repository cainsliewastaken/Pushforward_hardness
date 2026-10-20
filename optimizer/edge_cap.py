"""TEST (paper/notes/KALMAN_PLAN.md 4b): cap the momentum gains of SOAP + Kalman so the top of the step operator stays below its
momentum edge. Every R steps, a_top = the largest eigenvalue of the optimizer's own momentum-free step operator lr P^1/2 G P^1/2
(SOAP's basis Q and second moment v from the live state; G on the first CB pairs of the step batch; exact forward-mode products, fp32)
by a warm-started power iteration (ITERS products; 20 the first time), kept as a running upper bound
A = max(a_top, DECAY x previous A). The edge of a mode with gain K is 2 (2 - K) / K, so the largest gain that keeps the top below its
edge with margin M is
    K_cap = 4 / (M A + 2) ,
and every per-mode gain Kv and per-tensor gain K in the optimizer state is clamped to at most K_cap after each step (it binds only where
the adaptive gains have risen above it; the next step's multiplicative gain update can exceed it by at most exp(kal_eta), ~5 %).
Logs one 'edgecap' row per measurement.

weighted=True (--edge_cap_w 1, fork 2026-10-19): the cap is applied only in proportion to each mode's share of the top direction.
w_k = y_k^2, y = the power-iteration vector in SOAP's basis (per mode; a tensor with one scalar gain gets its total), normalised to sum 1;
w^ = w / max w. The energy-weighted gain along the direction, sum_k w_k K_k, is held at <= K_cap by
    K_k <- min(K_k, tau / w^_k) ,   tau the largest value (bisection) for which sum_k w_k min(K_k, tau / w^_k) <= K_cap ,
so a mode carrying the direction is capped near K_cap and a mode carrying none of it is untouched; nothing is clamped while the
weighted gain is already below K_cap. The weights are recomputed at every measurement."""
import math, time
import torch
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class EdgeCap:
    def __init__(self, net, opt, emit, margin=1.2, R=50, cb=32, iters=5, decay=0.98, start=0, weighted=False):
        self.net, self.opt, self.emit = net, opt, emit; self.M, self.R, self.cb, self.iters, self.decay, self.start = margin, R, cb, iters, decay, start
        self.P = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]; self.n = sum(p.numel() for p in self.P)
        self.grp = {}
        for g in opt.param_groups:
            for p in g['params']: self.grp[id(p)] = g
        self.v = None; self.A = 0.0; self.Kcap = 1.0; self.t = 0; self.weighted = weighted; self.W = None
        self.gen = torch.Generator(device=self.P[0].device); self.gen.manual_seed(4711)

    def flat(self, xs): return torch.cat([x.reshape(-1).float() for x in xs])
    def unflat(self, v):
        out, i = [], 0
        for p in self.P: k = p.numel(); out.append(v[i:i + k].view_as(p)); i += k
        return out

    def Phalf(self, v):                                               # (lr P)^1/2 v with SOAP's live state
        out = []
        for p, x in zip(self.P, self.unflat(v)):
            s = self.opt.state.get(p, {}); g = self.grp[id(p)]
            if 'exp_avg_sq' not in s or 'Q' not in s: out.append(torch.zeros_like(x)); continue   # before SOAP's first step / basis
            md, mpd = g.get('merge_dims', False), g.get('max_precond_dim', 10000)
            y = self.opt.project(x, s, merge_dims=md, max_precond_dim=mpd)
            y = y / (s['exp_avg_sq'].float().reshape(y.shape).sqrt() + g['eps']).sqrt()
            out.append(math.sqrt(g['lr']) * self.opt.project_back(y, s, merge_dims=md, max_precond_dim=mpd).reshape(x.shape))
        return self.flat(out)

    def Gv(self, X, v):
        V = tuple(self.unflat(v)); w = tuple(p.detach() for p in self.P)
        with torch.enable_grad():
            f = self.net(X)
            with sdpa_kernel(SDPBackend.MATH):
                u = jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, V)[1]
            g = torch.autograd.grad(f, self.P, grad_outputs=u.detach(), allow_unused=True)
        return (2 / f.numel()) * self.flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, self.P)])

    @torch.no_grad()
    def after_step(self, xb, step):
        if step <= self.start: return                                # SOAP's second moment is not formed during warmup: no tracking, no cap
        self.t += 1
        if self.t % self.R == 1 or self.R == 1:                      # measure (before the first cap and every R steps)
            keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
            torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
            try:
                t0 = time.time(); X = xb[:self.cb]
                if self.v is None: self.v = torch.randn(self.n, device=xb.device, generator=self.gen)
                v = self.v / self.v.norm(); lam = 0.0
                for _ in range(20 if self.A == 0.0 else self.iters):
                    w = self.Phalf(self.Gv(X, self.Phalf(v))); lam = float(v @ w); v = w / w.norm().clamp_min(1e-30)
                self.v = v; self.A = max(lam, self.decay ** self.R * self.A); self.Kcap = 4.0 / (self.M * self.A + 2.0)
                if self.weighted: self.W = self.mode_weights(v)
                secs = time.time() - t0
            finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep
        else: lam = secs = None
        if self.weighted:
            if self.W is None: return
            st_ = self.clamp_weighted()
            if lam is not None: self.emit('edgecap', dict(a_top=lam, A=self.A, Kcap=self.Kcap, secs=secs, **st_), step)
            return
        ncl = ntot = 0                                               # clamp the gains
        for p in self.P:
            s = self.opt.state.get(p, {})
            if s.get('Kv') is not None:
                kv = s['Kv']; ncl += int((kv > self.Kcap).sum()); ntot += kv.numel(); kv.clamp_(max=self.Kcap)
            if torch.is_tensor(s.get('K')) and s['K'].dim() == 0:
                ncl += int(float(s['K']) > self.Kcap); ntot += 1; s['K'].clamp_(max=self.Kcap)
        if lam is not None:
            self.emit('edgecap', dict(a_top=lam, A=self.A, Kcap=self.Kcap, clamped_share=ncl / max(ntot, 1), secs=secs), step)

    def mode_weights(self, v):                                         # the top direction's energy per mode, in SOAP's basis
        W = {}; tot = 0.0
        for p, x in zip(self.P, self.unflat(v)):
            s = self.opt.state.get(p, {}); g = self.grp[id(p)]
            if s.get('Kv') is not None and 'Q' in s:
                y = self.opt.project(x, s, merge_dims=g.get('merge_dims', False), max_precond_dim=g.get('max_precond_dim', 10000))
                W[id(p)] = y.float().pow(2).reshape(s['Kv'].shape)
            elif torch.is_tensor(s.get('K')) and s['K'].dim() == 0: W[id(p)] = x.float().pow(2).sum()
            else: continue
            tot += float(W[id(p)].sum())
        wmax = max(float(w.max()) for w in W.values()) / max(tot, 1e-30)
        return {k: (w / max(tot, 1e-30), (w / max(tot, 1e-30)) / max(wmax, 1e-30)) for k, w in W.items()}   # (w, w^)

    def clamp_weighted(self):
        ks, ws, hs = [], [], []
        for p in self.P:
            if id(p) not in self.W: continue
            s = self.opt.state[p]; w, wh = self.W[id(p)]; k = s['Kv'] if s.get('Kv') is not None else s['K']
            ks.append(k.reshape(-1).float()); ws.append(w.reshape(-1)); hs.append(wh.reshape(-1))
        Kf, Wf, Hf = torch.cat(ks), torch.cat(ws), torch.cat(hs); keff = float((Wf * Kf).sum()); neff = 1.0 / float((Wf ** 2).sum().clamp_min(1e-30))
        if keff <= self.Kcap: return dict(K_eff=keff, K_eff_after=keff, n_eff=neff, clamped_share=0.0, tau=float('inf'))
        Hc = Hf.clamp_min(1e-30); lo, hi = 0.0, float((Kf * Hc).max())
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if float((Wf * torch.minimum(Kf, mid / Hc)).sum()) <= self.Kcap: lo = mid
            else: hi = mid
        tau = lo; ncl = 0
        for p in self.P:
            if id(p) not in self.W: continue
            s = self.opt.state[p]; _, wh = self.W[id(p)]; cap = tau / wh.clamp_min(1e-30)
            if s.get('Kv') is not None: ncl += int((s['Kv'] > cap).sum()); s['Kv'].copy_(torch.minimum(s['Kv'], cap.to(s['Kv'].dtype)))
            else: ncl += int(float(s['K']) > float(cap)); s['K'].clamp_(max=float(cap))
        after = float((Wf * torch.minimum(Kf, tau / Hc)).sum())
        return dict(K_eff=keff, K_eff_after=after, n_eff=neff, clamped_share=ncl / Kf.numel(), tau=tau)
