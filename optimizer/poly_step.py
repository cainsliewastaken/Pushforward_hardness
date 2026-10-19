"""TEST (2026-10-18): the polynomial Gauss-Newton step of STABLE_PER_MODE_OPTIMIZER.md section 10.2, used by swin_kalman.py --poly d.

Per step, on the step's batch (curvature on its first --poly_cb pairs, gradient on the whole batch, or with --poly_gb on that many
pairs: the step's batch plus further batches from the stream):
  1. G v = (2/N) J^T J v with exact forward-mode J v (torch.func.jvp, math attention backend) and J^T by autograd;
  2. lambda_hat = top eigenvalue of G by --poly_power power iterations, warm-started from the previous step's vector;
     Lambda = --poly_margin x lambda_hat, mu = --poly_delta x Lambda;
  3. d = --poly Chebyshev iterations on (G + mu) z = g over the interval [mu, Lambda + mu] (Saad, Alg. 12.1), giving the residual
     r_C(G + mu) g with r_C the shifted Chebyshev polynomial, |r_C| <= eps = 1 / T_d((Lambda + 2 mu) / Lambda) on the interval;
     z' = z / (1 + eps) makes the residual polynomial (r_C + eps) / (1 + eps), in [0, 1] on the interval: every mode with eigenvalue
     in [0, Lambda] gets a(lambda) = c lambda q(lambda) in [0, c], no flip, at any d;
  4. Delta theta = - c z'; stage error rho = ||f(theta + Delta) - f(theta) - J Delta|| / ||J Delta|| on the curvature batch; Delta halved
     while rho > --poly_rho (at most 6 times);
  5. weights += Delta. All of it in fp32 (TF32 off inside the step). No momentum, no filter (the step acts on the raw minibatch gradient), no weight decay, no clipping.
p.grad is set to the minibatch gradient, so the harness's analysis hooks (--ring_dir) read the same quantity as for SOAP."""
import math, time
import torch, torch.nn.functional as F
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class PolyStep:
    def __init__(self, net, a, emit):
        self.net, self.a, self.emit = net, a, emit
        self.params = list(net.parameters()); self.names = [n for n, _ in net.named_parameters()]
        self.vtop = None; self.log = []; self.t = 0

    def _jv(self, X, V):
        w = tuple(p.detach() for p in self.params)
        with sdpa_kernel(SDPBackend.MATH):
            return jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, tuple(V))[1]

    @staticmethod
    def _dot(A, B): return sum((x * y).sum() for x, y in zip(A, B))

    def step(self, xb, yb, extra=()):
        keep = (torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False   # fp32: TF32's ~1e-3 forward noise swamps J Delta
        try: return self._step(xb, yb, extra)
        finally: torch.backends.cuda.matmul.allow_tf32, torch.backends.cudnn.allow_tf32 = keep

    def _step(self, xb, yb, extra=()):
        t0 = time.time(); a = self.a; P = self.params; self.t += 1
        with torch.enable_grad():
            out = self.net(xb); loss = F.mse_loss(out, yb)
            g = torch.autograd.grad(loss, P, allow_unused=True)
        g = [torch.zeros_like(p) if gi is None else gi.detach() for gi, p in zip(g, P)]
        for xe, ye in extra:                                                # --poly_gb: the gradient averaged over more batches
            with torch.enable_grad():
                ge = torch.autograd.grad(F.mse_loss(self.net(xe), ye), P, allow_unused=True)
            g = [gi + (torch.zeros_like(p) if x is None else x.detach()) for gi, x, p in zip(g, ge, P)]
        if extra: g = [gi / (1 + len(extra)) for gi in g]
        for p, gi in zip(P, g): p.grad = gi.clone()                         # for the analysis hooks
        Xc = xb[:a.poly_cb]
        with torch.enable_grad(): f0 = self.net(Xc)
        N = f0.numel(); nprod = [0]

        def Gv(V):
            nprod[0] += 1; u = self._jv(Xc, V)
            gg = torch.autograd.grad(f0, P, grad_outputs=u, retain_graph=True, allow_unused=True)
            return [(2 / N) * (torch.zeros_like(p) if x is None else x) for x, p in zip(gg, P)]
        # 2. top eigenvalue by warm-started power iteration
        v = self.vtop if self.vtop is not None else [torch.randn_like(p) for p in P]
        nv = math.sqrt(float(self._dot(v, v))); v = [x / nv for x in v]; lam = 0.0
        for _ in range(a.poly_power):
            w = Gv(v); lam = float(self._dot(v, w)); nw = math.sqrt(float(self._dot(w, w))); v = [x / nw for x in w]
        self.vtop = v; Lam = a.poly_margin * lam; mu = a.poly_delta * Lam
        # 3. Chebyshev iteration on (G + mu) z = g over [mu, Lam + mu]
        al, be = mu, Lam + mu; th = (be + al) / 2; dl = (be - al) / 2; s1 = th / dl; rho = 1 / s1
        z = [torch.zeros_like(p) for p in P]; r = [x.clone() for x in g]; dvec = [x / th for x in r]
        for k in range(a.poly):
            z = [x + y for x, y in zip(z, dvec)]
            if k + 1 == a.poly: break
            Ad = Gv(dvec); r = [x - (y + mu * dd) for x, y, dd in zip(r, Ad, dvec)]
            rho1 = 1 / (2 * s1 - rho); dvec = [rho1 * rho * x + (2 * rho1 / dl) * y for x, y in zip(dvec, r)]; rho = rho1
        Td = math.cosh(a.poly * math.acosh(s1)); eps = 1 / Td
        D = [-(a.poly_c / (1 + eps)) * x for x in z]
        # 4. stage error on the curvature batch, halving if needed
        JD = self._jv(Xc, D); w0 = [p.detach().clone() for p in P]; s = 1.0; rho_s = float('nan'); halv = 0
        with torch.no_grad():
            f0d = f0.detach()
            for halv in range(7):
                for p, x0, d in zip(P, w0, D): p.copy_(x0 + s * d)
                f1 = self.net(Xc); rho_s = float((f1 - f0d - s * JD).norm() / (s * JD).norm().clamp_min(1e-30))
                if rho_s <= a.poly_rho or halv == 6: break
                s *= 0.5
        dn = s * math.sqrt(float(self._dot(D, D)))
        rec = dict(step=self.t, lam=lam, Lam=Lam, mu=mu, eps=eps, rho=rho_s, scale=s, halvings=halv, step_norm=dn, loss=float(loss),
                   products=nprod[0] + 1, secs=time.time() - t0)
        self.log.append(rec)
        self.emit('poly', rec, None)                                      # every step (small rows)
        return loss.detach()
