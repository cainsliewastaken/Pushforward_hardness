"""TEST (paper/notes/KALMAN_PLAN.md 4b): cap the momentum gains of SOAP + Kalman so the top of the step operator stays below its
momentum edge. Every R steps, a_top = the largest eigenvalue of the optimizer's own momentum-free step operator lr P^1/2 G P^1/2
(SOAP's basis Q and second moment v from the live state; G on the first CB pairs of the step batch; exact forward-mode products, fp32)
by a warm-started power iteration (ITERS products; 20 the first time), kept as a running upper bound
A = max(a_top, DECAY x previous A). The edge of a mode with gain K is 2 (2 - K) / K, so the largest gain that keeps the top below its
edge with margin M is
    K_cap = 4 / (M A + 2) ,
and every per-mode gain Kv and per-tensor gain K in the optimizer state is clamped to at most K_cap after each step (it binds only where
the adaptive gains have risen above it; the next step's multiplicative gain update can exceed it by at most exp(kal_eta), ~5 %).
Logs one 'edgecap' row per measurement."""
import math, time
import torch
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class EdgeCap:
    def __init__(self, net, opt, emit, margin=1.2, R=50, cb=32, iters=5, decay=0.98, start=0):
        self.net, self.opt, self.emit = net, opt, emit; self.M, self.R, self.cb, self.iters, self.decay, self.start = margin, R, cb, iters, decay, start
        self.P = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]; self.n = sum(p.numel() for p in self.P)
        self.grp = {}
        for g in opt.param_groups:
            for p in g['params']: self.grp[id(p)] = g
        self.v = None; self.A = 0.0; self.Kcap = 1.0; self.t = 0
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
                secs = time.time() - t0
            finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep
        else: lam = secs = None
        ncl = ntot = 0                                               # clamp the gains
        for p in self.P:
            s = self.opt.state.get(p, {})
            if s.get('Kv') is not None:
                kv = s['Kv']; ncl += int((kv > self.Kcap).sum()); ntot += kv.numel(); kv.clamp_(max=self.Kcap)
            if torch.is_tensor(s.get('K')) and s['K'].dim() == 0:
                ncl += int(float(s['K']) > self.Kcap); ntot += 1; s['K'].clamp_(max=self.Kcap)
        if lam is not None:
            self.emit('edgecap', dict(a_top=lam, A=self.A, Kcap=self.Kcap, clamped_share=ncl / max(ntot, 1), secs=secs), step)
