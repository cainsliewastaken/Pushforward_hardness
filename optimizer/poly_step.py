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
  With --poly_ekf H: the Kalman filter on the parameters of STABLE_PER_MODE_OPTIMIZER.md section 13 (information form, diagonal P in
  the fixed coordinates, fading memory H, information B / kappa per unit curvature, damping 1 = the measured uncertainty).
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
        self.vtop = None; self.log = []; self.t = 0; self.Pi = None
        self.gen = torch.Generator(device='cuda'); self.gen.manual_seed(5150 + a.seed)

    def _jv(self, X, V):
        w = tuple(p.detach() for p in self.params)
        with sdpa_kernel(SDPBackend.MATH):
            return jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, tuple(V))[1]

    def _f2(self, X, U, V):                                                 # second directional derivative f''[U, V] (forward over forward)
        w = tuple(p.detach() for p in self.params)
        def jvu(*ps):
            with sdpa_kernel(SDPBackend.MATH):
                return jvp(lambda *qs: functional_call(self.net, dict(zip(self.names, qs)), (X,)), ps, tuple(U))[1]
        with sdpa_kernel(SDPBackend.MATH):
            return jvp(jvu, w, tuple(V))[1]

    def _hvp(self, X, Y, V):                                                # Hessian of the batch loss along V (reverse over reverse)
        P = self.params
        with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
            l = F.mse_loss(self.net(X), Y)
            gg = torch.autograd.grad(l, P, create_graph=True, allow_unused=True)
            dot = sum((x * v).sum() for x, v in zip(gg, V) if x is not None)
            hv = torch.autograd.grad(dot, P, allow_unused=True)
        return [torch.zeros_like(q) if h is None else h.detach() for h, q in zip(hv, P)]

    def _expand(self, Xc, Yc, f0, g, D):
        """Choose the step from f(theta + d) ~ f + J d + 1/2 f''[d, d] over span{D, -g, H g, previous step}: exact minimisation of the
        expanded model's loss on the curvature batch in that subspace, then halving until the third-order remainder <= --poly_rho."""
        a = self.a; P = self.params; t0 = time.time()
        flat = lambda L: torch.cat([x.reshape(-1) for x in L]); n_ = [q.numel() for q in P]
        def unflat(x):
            out, i = [], 0
            for q, m in zip(P, n_): out.append(x[i:i + m].view_as(q)); i += m
            return out
        cands = [flat(D), -flat(g), flat(self._hvp(Xc, Yc, g))]
        if getattr(self, 'Dprev', None) is not None: cands.append(flat(self.Dprev))
        B = []                                                              # Gram-Schmidt
        for c in cands:
            for b in B: c = c - (c @ b) * b
            nc = c.norm()
            if nc > 1e-8 * max(1.0, float(cands[0].norm())): B.append(c / nc)
        k = len(B); Bl = [unflat(b) for b in B]
        f0d = f0.detach(); r0 = (f0d - Yc).flatten(); Nn = r0.numel()
        U = torch.stack([self._jv(Xc, b).flatten() for b in Bl])            # J b_i
        W = torch.zeros(k, k, Nn, device=r0.device)
        for i in range(k):
            for j in range(i, k):
                W[i, j] = self._f2(Xc, Bl[i], Bl[j]).flatten(); W[j, i] = W[i, j]
        c0 = torch.stack([flat(D) @ b for b in B]).detach()                # start at the polynomial / Kalman step
        def model(c, sc=1.0):
            cc = sc * c; return cc @ U + 0.5 * torch.einsum('i,j,ijn->n', cc, cc, W)
        c = c0.clone().requires_grad_(True); opt = torch.optim.LBFGS([c], lr=1.0, max_iter=50, line_search_fn='strong_wolfe')
        def clos():
            opt.zero_grad(); l = ((r0 + model(c)) ** 2).mean(); l.backward(); return l
        opt.step(clos); c = c.detach()
        L_lin0 = float(((r0 + c0 @ U) ** 2).mean()); L_exp0 = float(((r0 + model(c0)) ** 2).mean()); L_exp = float(((r0 + model(c)) ** 2).mean())
        d = unflat(sum(ci * b for ci, b in zip(c, B)))
        w0 = [p.detach().clone() for p in P]; s = 1.0; halv = 0; rho3 = float('nan')
        with torch.no_grad():
            for halv in range(7):
                for p, x0, di in zip(P, w0, d): p.copy_(x0 + s * di)
                f1 = self.net(Xc).flatten(); pred = model(c, s)
                rho3 = float((f1 - f0d.flatten() - pred).norm() / pred.norm().clamp_min(1e-30))
                if rho3 <= a.poly_rho or halv == 6: break
                s *= 0.5
            L_act = float(((f1 - Yc.flatten()) ** 2).mean())
        Dfin = [s * x for x in d]; self.Dprev = Dfin
        info = dict(k=k, c0=c0.tolist(), c=c.tolist(), loss_now=float((r0 ** 2).mean()), model_at_poly_step=L_exp0, linear_at_poly_step=L_lin0,
                    model_at_chosen=L_exp, actual_after=L_act, remainder3=rho3, scale=s, secs=time.time() - t0)
        return d, s, rho3, halv, info

    def _box_step(self, Xc, f0, g, Gv, loss, t0, nprod):
        """Every mode moves the same size delta (set by the stage-error budget) unless its error can be cleared in less:
        smooth end = Ritz modes of G from a k-step Lanczos started at g (k = --poly), step -sign(g_j) min(|c g_j / lambda_j|, delta);
        rough end = the remainder of g outside that subspace, step -delta sign(g_r) per parameter coordinate (fixed coordinates).
        delta is doubled or halved (up to 6 trials) until the measured stage error lies in [rho/2, rho] and the batch loss falls."""
        a = self.a; P = self.params
        flat = lambda L: torch.cat([x.reshape(-1) for x in L]); n_ = [q.numel() for q in P]
        def unflat(x):
            out, i = [], 0
            for q, m in zip(P, n_): out.append(x[i:i + m].view_as(q)); i += m
            return out
        gf = flat(g); n = gf.numel(); k = a.poly
        Q = torch.zeros(k, n, device=gf.device); al = torch.zeros(k, dtype=torch.float64); be = torch.zeros(k, dtype=torch.float64)
        Q[0] = gf / gf.norm(); m = k
        for j in range(k):
            w = flat(Gv(unflat(Q[j]))); al[j] = float(w @ Q[j])
            w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); w = w - Q[:j + 1].T @ (Q[:j + 1] @ w); b_ = float(w.norm())
            if j + 1 < k:
                if b_ < 1e-12: m = j + 1; break
                be[j] = b_; Q[j + 1] = w / b_
        T = torch.diag(al[:m]) + torch.diag(be[:m - 1], 1) + torch.diag(be[:m - 1], -1); th, Y = torch.linalg.eigh(T)
        U = Q[:m].T @ Y.float().to(gf.device); th = th.float().to(gf.device); del Q
        cg = U.T @ gf; gr = gf - U @ cg; keep = th > 1e-12
        clear = torch.where(keep, a.poly_c * cg / th.clamp_min(1e-12), torch.zeros_like(cg))      # the step that clears mode j (scaled by c)
        f0d = f0.detach(); fl0 = f0d.flatten(); w0 = [p.detach().clone() for p in P]
        def build(dl):
            coef = -torch.sign(cg) * torch.minimum(clear.abs(), torch.full_like(cg, dl)); coef = torch.where(keep, coef, torch.zeros_like(coef))
            return U @ coef, coef                                            # g lies in the Krylov space started at g: no remainder (smoke 2026-10-18)
        dl = getattr(self, 'delta_prev', None) or 1e-4; trials = []; best = None
        lc0 = float(loss)
        for tr in range(7):
            Df, coef = build(dl); D = unflat(Df); JD = self._jv(Xc, D).flatten()
            with torch.no_grad():
                for p, x0, d in zip(P, w0, D): p.copy_(x0 + d)
                f1 = self.net(Xc).flatten()
                for p, x0 in zip(P, w0): p.copy_(x0)
            rho = float((f1 - fl0 - JD).norm() / JD.norm().clamp_min(1e-30))
            trials.append((dl, rho))
            if rho > a.poly_rho: dl *= 0.5; continue
            best = (dl, Df, coef, rho)
            if rho >= 0.5 * a.poly_rho or tr == 6: break
            dl *= 2.0
        if best is None: best = (dl, *build(dl), float('nan'))
        dl, Df, coef, rho = best[0], best[1], best[2], best[3]
        with torch.no_grad():
            for p, x0, d in zip(P, w0, unflat(Df)): p.copy_(x0 + d)
        self.delta_prev = dl
        nclip = int(((clear.abs() > dl) & keep).sum()); sm = float((U @ coef).norm()); rough = float(gr.norm())
        rec = dict(step=self.t, delta=dl, rho=rho, trials=[(float(x), float(y)) for x, y in trials], ritz_top=float(th.max()), ritz_min=float(th.min()),
                   modes_clipped=nclip, k=m, smooth_norm=sm, rough_norm=rough, rough_grad_share=float((gr @ gr) / (gf @ gf)), loss=lc0,
                   products=nprod[0] + len(trials), secs=time.time() - t0, step_norm=float(Df.norm()))
        self.log.append(rec); self.emit('poly', rec, None)
        return loss.detach()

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
        if a.poly_box:                                                      # --poly_box: equal-size Taylor-radius step (note section 14)
            return self._box_step(Xc, f0, g, Gv, loss, t0, nprod)
        ekf = a.poly_ekf > 0
        if ekf:                                                             # --poly_ekf H: Kalman filter on the parameters (note section 13)
            dG = [torch.zeros_like(p) for p in P]                           # diag(G) on the curvature batch from output probes
            for _ in range(a.poly_dprobes):
                u = torch.randn(f0.shape, device=f0.device, generator=self.gen)
                gg = torch.autograd.grad(f0, P, grad_outputs=u, retain_graph=True, allow_unused=True)
                dG = [d + (torch.zeros_like(p) if x is None else x * x) for d, x, p in zip(dG, gg, P)]
            dG = [(2 / N) * d / a.poly_dprobes for d in dG]
            info = xb.shape[0] * (1 + len(extra)) / a.poly_kappa                # information per unit curvature: B / kappa
            if self.Pi is None: self.Pi = [info * d for d in dG]               # first batch: its own information
            else: self.Pi = [(1 - 1 / a.poly_ekf) * q + info * d for q, d in zip(self.Pi, dG)]   # fading memory = drift of the kernel
            fl = 1e-3 * float(torch.cat([q.flatten() for q in self.Pi]).median())
            Ph = [(q + fl).rsqrt() for q in self.Pi]                         # P^1/2 = Pi^-1/2 (diagonal, fixed coordinates)
            Graw = Gv
            def Gv(V):                                                      # G~_P = (B / kappa) P^1/2 G P^1/2
                return [info * ph * w for ph, w in zip(Ph, Graw([ph * v for ph, v in zip(Ph, V)]))]
            g_raw = g; g = [info * ph * x for ph, x in zip(Ph, g)]           # right-hand side (B / kappa) P^1/2 g
        # 2. top eigenvalue by warm-started power iteration
        v = self.vtop if self.vtop is not None else [torch.randn_like(p) for p in P]
        nv = math.sqrt(float(self._dot(v, v))); v = [x / nv for x in v]; lam = 0.0
        for _ in range(a.poly_power):
            w = Gv(v); lam = float(self._dot(v, w)); nw = math.sqrt(float(self._dot(w, w))); v = [x / nw for x in w]
        self.vtop = v; Lam = a.poly_margin * lam; mu = a.poly_delta * Lam
        if ekf: mu = max(1.0, mu)                                           # damping 1 = the measured uncertainty, or the polynomial's resolution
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
        if ekf: D = [ph * x for ph, x in zip(Ph, D)]; g = g_raw                # Delta theta = -c P^1/2 (G~_P + mu)^-1 (B / kappa) P^1/2 g
        exp_info = None
        if a.poly_expand:                                                   # --poly_expand: the step chosen from the curvature-expanded model
            D, s, rho_s, halv, exp_info = self._expand(Xc, yb[:a.poly_cb], f0, g_raw if ekf else g, D)
        else:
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
        if ekf:
            pc = torch.cat([ph.flatten() for ph in Ph]) ** 2; qp = torch.quantile(pc[torch.randperm(pc.numel(), device=pc.device)[:1_000_000]], torch.tensor([0.01, 0.5, 0.99], device=pc.device)).tolist()
        rec = dict(step=self.t, lam=lam, Lam=Lam, mu=mu, eps=eps, rho=rho_s, P_q=(qp if ekf else None), expand=exp_info, scale=s, halvings=halv, step_norm=dn, loss=float(loss),
                   products=nprod[0] + 1, secs=time.time() - t0)
        self.log.append(rec)
        self.emit('poly', rec, None)                                      # every step (small rows)
        return loss.detach()
