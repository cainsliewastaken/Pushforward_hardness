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
  4. stage error rho on the curvature batch; the whole step halved while rho > --poly_rho (up to 6 times); if it is still above, the
     bulk step is rejected (only the exact top step is taken) and Lambda is doubled.
  Lambda = max(MARGIN x power estimate, --polys_lamdecay x previous Lambda): a running upper bound (power estimates are lower bounds;
  an underestimated Lambda lets the Chebyshev polynomial amplify the directions above it, which blew up seed 4 at step 55, 17.16).
SOAP itself is not stepped; its state only supplies the basis. Logs one 'polys' row per step."""
import math, time
import torch, torch.nn as nn, torch.nn.functional as F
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
        self.inM = {i for i, _, _ in self.M}; self.v = None; self.gen = torch.Generator(device=dev); self.gen.manual_seed(7070 + a.seed)
        print(f'polys: {self.U.shape[0]} exact top modes (theta {float(self.TH.min()):.3g} .. {float(self.TH.max()):.4g}); SOAP basis on {len(self.M)} matrices, '
              f'{len(self.P) - len(self.M)} tensors elementwise; d {a.polys_d}, mu = Lambda / {a.polys_mu:g}, C {a.polys_c}', flush=True)

    def flat(self, xs): return torch.cat([x.reshape(-1).float() for x in xs])
    def unflat(self, v):
        out, i = [], 0
        for p in self.P: k = p.numel(); out.append(v[i:i + k].view_as(p)); i += k
        return out
    def Pj(self, v): return v - self.U.T @ (self.U @ v)
    def jv(self, X, v):
        w = tuple(p.detach() for p in self.P)
        with sdpa_kernel(SDPBackend.MATH):
            return jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, tuple(self.unflat(v)))[1]
    def Gop(self, X):
        f = self.net(X); N = f.numel()
        def Gv(v):
            u = self.jv(X, v); g = torch.autograd.grad(f, self.P, grad_outputs=u, retain_graph=True, allow_unused=True)
            return (2 / N) * self.flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, self.P)])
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
        self.refresh_secs = time.time() - t0

    def T(self, v):                                                      # P^1/2 v
        V = self.unflat(v); out = []
        Mi = {i: (QL, QR) for i, QL, QR in self.M}
        for j, x in enumerate(V):
            if j in Mi:
                QL, QR = Mi[j]; x2 = x.reshape(QL.shape[0], -1); out.append((QL @ ((QL.T @ x2 @ QR) / self.d[j].sqrt()) @ QR.T).reshape(x.shape))
            else: out.append(x / self.d[j].sqrt())
        return self.flat(out)

    def step(self, xb, yb):
        keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        try: return self._step(xb, yb)
        finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep

    def _step(self, xb, yb):
        a = self.a; t0 = time.time(); C = a.polys_c
        if self.t % a.polys_R == 0: self.refresh()
        self.t += 1; Xc = xb[:a.polys_cb]
        with torch.enable_grad():
            loss = F.mse_loss(self.net(xb), yb); g = self.flat(torch.autograd.grad(loss, self.P))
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
            eps = 1 / math.cosh(a.polys_d * math.acosh(s1))
            top = -(self.U.T @ (C * (self.U @ g) / self.TH)); bulk = -self.Pj(self.T(C * z / (1 + eps))); D = top + bulk
            JD = self.jv(Xc, D).detach()
        w0 = [p.detach().clone() for p in self.P]; Du = self.unflat(D); s = 1.0
        with torch.no_grad():
            f0 = self.net(Xc)
            for halv in range(7):
                for p, x0, d_ in zip(self.P, w0, Du): p.copy_(x0 + s * d_)
                f1 = self.net(Xc); rho = float((f1 - f0 - s * JD).norm() / (s * JD).norm().clamp_min(1e-30))
                if rho <= a.poly_rho: break
                s *= 0.5
            rejected = rho > a.poly_rho                                  # still outside the Taylor radius: keep only the exact top step
            if rejected:
                Dt = self.unflat(top)
                for p, x0, d_ in zip(self.P, w0, Dt): p.copy_(x0 + d_)
                self.Lam = 2.0 * self.Lam; s = 0.0                       # a failed step means Lambda was too low: raise it
        rec = dict(step=self.t, lamS=lam, Lam=Lam, mu=mu, rho=rho, scale=s, rejected=bool(rejected), top_norm=float(top.norm()), bulk_norm=float(bulk.norm()),
                   loss=float(loss), secs=time.time() - t0, refresh_secs=getattr(self, 'refresh_secs', 0.0) if self.t % a.polys_R == 1 else 0.0)
        self.emit('polys', rec, None)
        return loss.detach()
