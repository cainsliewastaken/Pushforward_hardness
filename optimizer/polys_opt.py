"""TEST (STABLE_PER_MODE_OPTIMIZER.md 17.15): the exact top plus a nonnegative-residual polynomial in the preconditioned kernel, as a
training step inside swin_kalman.py (--polys BASIS_FILE). Per step, on the step's batch (gradient on all of it, curvature on the first
--polys_cb pairs), fp32:
  1. g = the raw batch gradient (no clipping, no weight decay, no momentum);
  2. top: Delta_top = -U diag(C / theta) U^T g, U = the stored top Ritz vectors (basis_repro.py, theta >= THMIN, converged), fixed;
  3. bulk: S = T (I - U U^T) G_B (I - U U^T) T with T = P^1/2, P = SOAP's eigenbasis (from the optimizer's state at the start, fixed)
     with 1 / d per coordinate, d from NPR deflated output probes, refreshed every --polys_R steps (elementwise for tensors SOAP does
     not precondition as a matrix); Lambda = MARGIN x a warm-started power estimate of the top of S (3 products per step);
     z = Chebyshev iteration on (S + mu) z = T (I - U U^T) g over [mu, Lambda + mu], mu = Lambda / --polys_mu, degree --polys_d;
     Delta_bulk = -(I - U U^T) T (C z / (1 + eps));
  4. stage error rho on the curvature batch; the bulk part halved while rho > --poly_rho (up to 6 times; the exact top is kept whole); if it is still above, the
     bulk step is rejected (only the exact top step is taken) and Lambda is doubled.
  Lambda = max(MARGIN x power estimate, --polys_lamdecay x previous Lambda): a running upper bound (power estimates are lower bounds;
  an underestimated Lambda lets the Chebyshev polynomial amplify the directions above it, which blew up seed 4 at step 55, 17.16).
Options against overshoot (2026-10-19): --polys_eta k moves the part below the floor at a preconditioned-gradient rate
(+ eta r(S), eta = k / mu: no damping below the floor); --polys_beta b averages the bulk step over steps (an overshooting direction
alternates sign and cancels, a persistent one passes); --polys_wd w multiplies every weight matrix by (1 - w) after each step.
Data parallel (torchrun): each rank holds its slice of the global batch; gradients, curvature products and the stage error are summed
over ranks; the per-coordinate curvature d is computed on rank 0 and broadcast. SOAP itself is not stepped; its state only supplies
the basis. Logs one 'polys' row per step."""
import math, time
import torch, torch.nn as nn, torch.nn.functional as F
import torch.distributed as dist
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class PolySStep:
    def __init__(self, net, opt, a, emit, xprobe):
        self.net, self.a, self.emit, self.XP = net, a, emit, xprobe
        self.P = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]; self.n = sum(p.numel() for p in self.P)
        self.idx = {id(p): i for i, p in enumerate(self.P)}; dev = self.P[0].device; self.t = 0
        d = torch.load(a.polys, weights_only=False, map_location='cpu'); th = torch.as_tensor(d['th']); res = torch.as_tensor(d['res'])
        keep = (th >= a.polys_thmin) & (res <= 0.1 * th)
        self.U = d['V'][torch.nonzero(keep).flatten()].to(dev).float(); self.U /= self.U.norm(dim=1, keepdim=True); self.TH = th[keep].float().to(dev); del d
        self.M = []                                                       # (weight param index, QL, QR) for SOAP's 2-D bases
        for m in net.modules():
            if isinstance(m, nn.Linear):
                Q = opt.state[m.weight].get('Q', [])
                if len(Q) == 2 and len(Q[0]) and len(Q[1]) and Q[0].shape[0] == m.weight.shape[0] and Q[1].shape[0] == m.weight.shape[1]:
                    self.M.append((self.idx[id(m.weight)], Q[0].float().clone(), Q[1].float().clone()))
        self.W = dist.get_world_size() if dist.is_available() and dist.is_initialized() else 1; self.rank = dist.get_rank() if self.W > 1 else 0; self.mb = None
        self.inM = {i for i, _, _ in self.M}; self.v = None; self.gen = torch.Generator(device=dev); self.gen.manual_seed(7070 + a.seed)
        print(f'polys: {self.U.shape[0]} exact top modes (theta {float(self.TH.min()):.3g} .. {float(self.TH.max()):.4g}); SOAP basis on {len(self.M)} matrices, '
              f'{len(self.P) - len(self.M)} tensors elementwise; d {a.polys_d}, mu = Lambda / {a.polys_mu:g}, C {a.polys_c}', flush=True)

    def flat(self, xs): return torch.cat([x.reshape(-1).float() for x in xs])
    def unflat(self, v):
        out, i = [], 0
        for p in self.P: k = p.numel(); out.append(v[i:i + k].view_as(p)); i += k
        return out
    def Pj(self, v): return v - self.U.T @ (self.U @ v)
    def ar(self, x):                                                     # sum over ranks
        if self.W > 1: dist.all_reduce(x)
        return x
    def jv(self, X, v):
        w = tuple(p.detach() for p in self.P)
        with sdpa_kernel(SDPBackend.MATH):
            return jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, tuple(self.unflat(v)))[1]
    def Gop(self, X, cs=32):                                             # G of the global curvature batch (this rank's slice, summed), in chunks
        N = X[0].numel() * len(X) * self.W
        def Gv(v):
            out = torch.zeros(self.n, device=v.device)
            for c0 in range(0, len(X), cs):
                Xc = X[c0:c0 + cs]; f = self.net(Xc); u = self.jv(Xc, v)
                g = torch.autograd.grad(f, self.P, grad_outputs=u, allow_unused=True)
                out += self.flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, self.P)])
            return self.ar((2 / N) * out)
        return Gv

    def refresh(self):                                                   # d per coordinate from deflated output probes
        a = self.a; X = self.XP; t0 = time.time()
        with torch.enable_grad():
            f = self.net(X); N = f.numel()
            JU = torch.stack([self.jv(X, self.U[k]).detach().flatten() for k in range(self.U.shape[0])], 1); Vo, _ = torch.linalg.qr(JU); del JU
            acc = [torch.zeros_like(p, dtype=torch.float32) for p in self.P]; accM = {i: torch.zeros(QL.shape[0], QR.shape[0], device=QL.device) for i, QL, QR in self.M}
            for r in range(a.polys_npr):
                u = torch.randn(N, device=f.device, generator=self.gen); u = u - Vo @ (Vo.T @ u)
                g = torch.autograd.grad(f, self.P, grad_outputs=u.view_as(f), retain_graph=r < a.polys_npr - 1, allow_unused=True)
                for j, gi in enumerate(g):
                    if gi is None: continue
                    if j in self.inM: continue
                    acc[j] += gi.float() ** 2
                for i, QL, QR in self.M: accM[i] += (QL.T @ g[i].float().reshape(QL.shape[0], -1) @ QR) ** 2
        self.d = {}
        for i, QL, QR in self.M: dd = accM[i] * (2 / N) / a.polys_npr; self.d[i] = dd.clamp_min(a.polys_floor * float(dd.median()))
        for j in range(len(self.P)):
            if j in self.inM: continue
            dd = acc[j] * (2 / N) / a.polys_npr; self.d[j] = dd.clamp_min(a.polys_floor * float(dd.median()) + 1e-30)
        if self.W > 1:                                                   # every rank uses rank 0's d (replicas must stay identical)
            for k_ in sorted(self.d): dist.broadcast(self.d[k_], 0)
        self.refresh_secs = time.time() - t0

    def T(self, v):                                                      # P^1/2 v
        V = self.unflat(v); out = []
        Mi = {i: (QL, QR) for i, QL, QR in self.M}
        for j, x in enumerate(V):
            if j in Mi:
                QL, QR = Mi[j]; x2 = x.reshape(QL.shape[0], -1); out.append((QL @ ((QL.T @ x2 @ QR) / self.d[j].sqrt()) @ QR.T).reshape(x.shape))
            else: out.append(x / self.d[j].sqrt())
        return self.flat(out)

    def step(self, xb, yb, xc=None):
        keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        try: return self._step(xb, yb, xc)
        finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep

    def _step(self, xb, yb, xc=None):
        a = self.a; t0 = time.time(); C = a.polys_c
        if self.t % a.polys_R == 0: self.refresh()
        self.t += 1; Xall = xb if xc is None else torch.cat([xb, xc]); Xc = Xall[:max(1, a.polys_cb // self.W)]   # curvature batch: step batch + extra draws
        with torch.enable_grad():
            lloss = F.mse_loss(self.net(xb), yb)
            g = self.ar(self.flat(torch.autograd.grad(lloss / self.W, self.P))); loss = self.ar(lloss.detach() / self.W)
            Gv = self.Gop(Xc); S = lambda v: self.T(self.Pj(Gv(self.Pj(self.T(v)))))
            if self.v is None: self.v = torch.randn(self.n, device=g.device, generator=self.gen)
            v = self.v / self.v.norm()
            for _ in range(3 if self.t > 1 else 15): w = S(v); lam = float(v @ w); v = w / w.norm()
            self.v = v                                               # Lambda must bound the top from ABOVE (10.7): a running bound that
            Lam = max(a.polys_margin * lam, a.polys_lamdecay * getattr(self, 'Lam', 0.0)); self.Lam = Lam; mu = Lam / a.polys_mu   # decays slowly
            b = self.T(self.Pj(g)); al, be = mu, Lam + mu; th = (be + al) / 2; dl = (be - al) / 2; s1 = th / dl; rho_c = 1 / s1
            z = torch.zeros_like(b); r = b.clone(); dv = r / th
            for k in range(a.polys_d):
                z = z + dv
                if k + 1 == a.polys_d: break
                r = r - (S(dv) + mu * dv); rho1 = 1 / (2 * s1 - rho_c); dv = rho1 * rho_c * dv + (2 * rho1 / dl) * r; rho_c = rho1
            eps = 1 / math.cosh(a.polys_d * math.acosh(s1)); z = z / (1 + eps); zs = C * z
            if a.polys_eta > 0: zs = zs + (a.polys_eta / mu) * (b - S(z))      # no damping below the floor: + eta r(S) b
            top = -(self.U.T @ (C * (self.U @ g) / self.TH)); bulk = -self.Pj(self.T(zs))
            if a.polys_beta > 0:                                         # average the bulk step: alternating (overshooting) parts cancel
                self.mb = bulk if self.mb is None else a.polys_beta * self.mb + (1 - a.polys_beta) * bulk; bulk = self.mb
            JT_ = self.jv(Xc, top).detach(); JB_ = self.jv(Xc, bulk).detach()   # only the bulk is scaled back; the exact top is kept whole
        w0 = [p.detach().clone() for p in self.P]; s = 1.0
        with torch.no_grad():
            f0 = self.net(Xc)
            for halv in range(7):
                Du = self.unflat(top + s * bulk); JD = JT_ + s * JB_
                for p, x0, d_ in zip(self.P, w0, Du): p.copy_(x0 + d_)
                f1 = self.net(Xc); nd = self.ar(torch.stack([(f1 - f0 - JD).pow(2).sum(), JD.pow(2).sum()]))
                rho = float(nd[0].sqrt() / nd[1].sqrt().clamp_min(1e-30))
                if rho <= a.poly_rho: break
                s *= 0.5
            rejected = rho > a.poly_rho                                  # still outside the Taylor radius: keep only the exact top step
            if rejected:
                Dt = self.unflat(top)
                for p, x0, d_ in zip(self.P, w0, Dt): p.copy_(x0 + d_)
                self.Lam = 2.0 * self.Lam; s = 0.0                       # a failed step means Lambda was too low: raise it
                if self.mb is not None: self.mb = self.mb * 0.0
            if a.polys_wd > 0:
                for p in self.P:
                    if p.dim() >= 2: p.mul_(1 - a.polys_wd)
        rec = dict(step=self.t, lamS=lam, Lam=Lam, mu=mu, rho=rho, scale=s, rejected=bool(rejected), top_norm=float(top.norm()), bulk_norm=float(bulk.norm()),
                   loss=float(loss), secs=time.time() - t0, refresh_secs=getattr(self, 'refresh_secs', 0.0) if self.t % a.polys_R == 1 else 0.0)
        self.emit('polys', rec, None)
        return loss.detach()
