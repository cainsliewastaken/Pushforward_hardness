"""TEST (STABLE_PER_MODE_OPTIMIZER.md 17, M1b): the hybrid step. The top modes are taken exactly, SOAP takes the rest.

U = the stored Ritz vectors of G with theta >= THMIN (basis_repro.py, set A, converged, reproducible down to theta ~ 1, 13.3), fixed for
the run. Each step, with g the raw (unclipped) training-batch gradient and Delta_S the step SOAP would take:
    Delta = (I - U U^T) Delta_S  -  U diag(c / theta) U^T g ,
i.e. every top mode is moved at its own rate a = c (clear the fraction c of its error), and SOAP's step is kept only outside the top.
deflate = 0: SOAP's own state (momentum, second moments, basis) is updated from the clipped gradient as usual; only the applied step
changes. deflate = 1: SOAP is given the gradient with the top projected out, (I - U U^T) g, so its basis and second moments describe the
bulk only (the top carries ~98 % of the gradient's energy at SOAP 24k, frontier_probe R1).
Logs every LOG steps: norms of the two parts and the top coordinates' share of the gradient."""
import torch
from torch.func import jvp, functional_call
from torch.nn.attention import sdpa_kernel, SDPBackend


class HybridTop:
    def __init__(self, net, path, thmin=1.0, c=0.5, emit=None, log=50, deflate=0, diag=0, aware=0, cb=32, refresh=0, rcb=32, mult=1.0, rho=0.0, gcb=16):
        """mult: the bulk step (SOAP's step outside the top) multiplied by this factor, i.e. the bulk's lr raised while SOAP's own state is
        untouched (LIFT_STEP.md 9: with the top exact, the bulk's linear edge allows ~3x at SOAP's tuned lr). rho > 0: stage-error guard,
        the relative Taylor remainder ||f(w) - f(w0) - J d|| / ||J d|| of the whole step on gcb pairs of the batch (fp32), the bulk
        multiplier halved while it exceeds rho (at most 4 times); logged as hyb_rho / hyb_mult_used."""
        d = torch.load(path, weights_only=False, map_location='cpu'); th = torch.as_tensor(d['th']); res = torch.as_tensor(d['res'])
        keep = (th >= thmin) & (res <= 0.1 * th)
        self.P = list(net.parameters()); dev = self.P[0].device; self.names = [n for n, _ in net.named_parameters()]; self.diag = diag; self.aware = aware; self.cb = cb; self.net = net; self.refresh = refresh; self.rcb = rcb; self.R = None; self.nref = 0
        self.mult, self.rho, self.gcb = mult, rho, gcb; self.last_rho, self.last_mult, self.nhalf = float('nan'), mult, 0
        self.U = d['V'][torch.nonzero(keep).flatten()].to(dev).float(); self.U /= self.U.norm(dim=1, keepdim=True)
        self.th = th[keep].float().to(dev); self.c, self.emit, self.logk, self.t, self.deflate = c, emit, log, 0, deflate
        print(f'hybrid (deflate {deflate}): {self.U.shape[0]} top modes (theta {float(self.th.min()):.3g} .. {float(self.th.max()):.4g}) from {path}, c {c}', flush=True)

    def flat(self, xs):
        return torch.cat([x.reshape(-1).float() for x in xs])

    def Gv(self, X, v):                                  # G v = (2/N) J^T J v on X (exact forward-mode J v, fp32)
        keep = torch.backends.cuda.matmul.allow_tf32; torch.backends.cuda.matmul.allow_tf32 = False
        try:
            V = []; i = 0
            for p in self.P: k = p.numel(); V.append(v[i:i + k].view_as(p)); i += k
            w = tuple(p.detach() for p in self.P)
            with torch.enable_grad():
                f = self.net(X)
                with sdpa_kernel(SDPBackend.MATH):
                    u = jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, tuple(V))[1]
                g = torch.autograd.grad(f, self.P, grad_outputs=u.detach(), allow_unused=True)
            return (2 / f.numel()) * self.flat([torch.zeros_like(q) if gi is None else gi for gi, q in zip(g, self.P)])
        finally: torch.backends.cuda.matmul.allow_tf32 = keep

    def Gv_jv(self, X, v):                               # exact J v on X (forward mode, fp32), flat output
        V = []; i = 0
        for p in self.P: k = p.numel(); V.append(v[i:i + k].view_as(p)); i += k
        w = tuple(p.detach() for p in self.P)
        with torch.enable_grad(), sdpa_kernel(SDPBackend.MATH):
            return jvp(lambda *ps: functional_call(self.net, dict(zip(self.names, ps)), (X,)), w, tuple(V))[1].detach().flatten()

    def refresh_top(self, X):                           # Rayleigh-Ritz in span(U) at the current weights: exact curvatures, the rotation
        k = self.U.shape[0]; W = torch.zeros_like(self.U)  # inside the span, and the residuals R = G U - Theta U (the coupling of the top
        for i in range(k): W[i] = self.Gv(X, self.U[i])    # to everything else); k curvature products on X
        M = self.U @ W.T; M = 0.5 * (M + M.T); th, Q = torch.linalg.eigh(M.double()); th, Q = th.float(), Q.float()
        self.U = Q.T @ self.U; W = Q.T @ W; self.th = th.clamp_min(1e-3); self.R = W - self.th[:, None] * self.U; del W
        self.nref += 1

    def before(self, cf, xb=None):                       # p.grad holds the clipped gradient; called just before opt.step()
        self.w0 = self.flat([p.detach() for p in self.P])
        gc = self.flat([(p.grad if p.grad is not None else torch.zeros_like(p)) for p in self.P]); self.g = gc / max(cf, 1e-12)
        self.gc = gc; self.xb = xb
        if self.refresh and xb is not None and self.t % self.refresh == 0:   # keep the top current (before SOAP's step, at w0)
            self.refresh_top(xb[:self.rcb])
        if self.deflate:                                 # SOAP sees only the bulk of the (clipped) gradient
            gb = gc - self.U.T @ (self.U @ gc); i = 0
            with torch.no_grad():
                for p in self.P:
                    n = p.numel()
                    if p.grad is not None: p.grad.copy_(gb[i:i + n].view_as(p).to(p.grad.dtype))
                    i += n

    @torch.no_grad()
    def after(self, step):                               # called just after opt.step(): replace the top part of SOAP's step
        dS = self.flat([p.detach() for p in self.P]) - self.w0; cg = self.U @ self.g
        bulk = dS - self.U.T @ (self.U @ dS)
        if self.R is not None:                           # U^T G bulk = R bulk (U^T bulk = 0): the bulk step's push on each top mode, from the
            kick = self.R @ bulk                         # residuals of the last refresh, cancelled in full by the top step
        elif self.aware and self.xb is not None:           # step-aware: the bulk step moves the top modes' gradient by U^T G bulk (coupling
            ws = self.flat([p.detach() for p in self.P]); i = 0  # of inexact / stale U); the top step targets the gradient after it
            for p in self.P: k = p.numel(); p.copy_(self.w0[i:i + k].view_as(p).to(p.dtype)); i += k
            kick = sum(self.U @ self.Gv(self.xb[c0:c0 + 32], bulk) for c0 in range(0, min(self.cb, len(self.xb)), 32)) / len(range(0, min(self.cb, len(self.xb)), 32))
            i = 0
            for p in self.P: k = p.numel(); p.copy_(ws[i:i + k].view_as(p).to(p.dtype)); i += k
        else: kick = torch.zeros_like(cg)
        if self.R is None and not self.aware: kick = torch.zeros_like(cg)
        mult = self.mult; bulk0 = bulk
        def place(w):
            i = 0
            for p in self.P: n = p.numel(); p.copy_(w[i:i + n].view_as(p).to(p.dtype)); i += n
        def step_of(m):                                  # the whole step at bulk multiplier m (the kick scales with the bulk)
            b = m * bulk0; k = (self.R @ b) if self.R is not None else kick * m
            return b, -(self.U.T @ ((self.c * cg + k) / self.th))
        bulk, top = step_of(mult)
        if self.rho > 0 and self.xb is not None:         # stage-error guard on gcb pairs, fp32: halve the bulk multiplier while rho > self.rho
            X = self.xb[:self.gcb]; keep = torch.backends.cuda.matmul.allow_tf32; torch.backends.cuda.matmul.allow_tf32 = False
            try:
                place(self.w0); f0 = self.net(X).flatten(); self.nhalf = 0
                for _ in range(5):
                    d = bulk + top; Jd = self.Gv_jv(X, d); place(self.w0 + d); f1 = self.net(X).flatten()
                    self.last_rho = float((f1 - f0 - Jd).norm() / Jd.norm().clamp_min(1e-30))
                    if self.last_rho <= self.rho or self.nhalf >= 4: break
                    mult *= 0.5; self.nhalf += 1; bulk, top = step_of(mult)
            finally: torch.backends.cuda.matmul.allow_tf32 = keep
        self.last_mult = mult
        w = self.w0 + bulk + top; i = 0                  # the kick cancelled in full, c on the own error
        for p in self.P:
            n = p.numel(); p.copy_(w[i:i + n].view_as(p).to(p.dtype))
            if self.deflate and p.grad is not None: p.grad.copy_(self.gc[i:i + n].view_as(p).to(p.grad.dtype))   # probes read the full gradient
            i += n
        self.t += 1
        if self.emit is not None and self.t % self.logk == 0:
            rec = dict(top_norm=float(top.norm()), bulk_norm=float(bulk.norm()), soap_top_norm=float((dS - bulk0).norm()),
                       grad_top_share=float(cg @ cg / (self.g @ self.g)), kick_over_grad=float(kick.norm() / cg.norm().clamp_min(1e-30)), refreshes=self.nref, th_max=float(self.th.max()), bulk_max=float(bulk.abs().max()), g_norm=float(self.g.norm()),
                       hyb_rho=self.last_rho, hyb_mult_used=self.last_mult, hyb_halvings=self.nhalf)
            if self.diag > 1: rec['cg'] = cg.tolist()         # every top mode's gradient coordinate (sign flips = overshoot)
            if self.diag:                                    # per tensor: the largest element of SOAP's step (where a blow-up starts)
                i = 0; worst = (0.0, '')
                for nm, p in zip(self.names, self.P):
                    k = p.numel(); mx = float(bulk[i:i + k].abs().max()); i += k
                    if mx > worst[0]: worst = (mx, nm)
                rec['bulk_max_tensor'] = worst[1]
            self.emit('hybrid', rec, step)
        del self.w0, self.g, self.gc, self.xb
