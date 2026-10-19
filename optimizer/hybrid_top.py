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


class HybridTop:
    def __init__(self, net, path, thmin=1.0, c=0.5, emit=None, log=50, deflate=0):
        d = torch.load(path, weights_only=False, map_location='cpu'); th = torch.as_tensor(d['th']); res = torch.as_tensor(d['res'])
        keep = (th >= thmin) & (res <= 0.1 * th)
        self.P = list(net.parameters()); dev = self.P[0].device
        self.U = d['V'][torch.nonzero(keep).flatten()].to(dev).float(); self.U /= self.U.norm(dim=1, keepdim=True)
        self.th = th[keep].float().to(dev); self.c, self.emit, self.logk, self.t, self.deflate = c, emit, log, 0, deflate
        print(f'hybrid (deflate {deflate}): {self.U.shape[0]} top modes (theta {float(self.th.min()):.3g} .. {float(self.th.max()):.4g}) from {path}, c {c}', flush=True)

    def flat(self, xs):
        return torch.cat([x.reshape(-1).float() for x in xs])

    def before(self, cf):                                # p.grad holds the clipped gradient; called just before opt.step()
        self.w0 = self.flat([p.detach() for p in self.P])
        gc = self.flat([(p.grad if p.grad is not None else torch.zeros_like(p)) for p in self.P]); self.g = gc / max(cf, 1e-12)
        self.gc = gc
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
        top = -(self.U.T @ (self.c * cg / self.th)); bulk = dS - self.U.T @ (self.U @ dS); w = self.w0 + bulk + top; i = 0
        for p in self.P:
            n = p.numel(); p.copy_(w[i:i + n].view_as(p).to(p.dtype))
            if self.deflate and p.grad is not None: p.grad.copy_(self.gc[i:i + n].view_as(p).to(p.grad.dtype))   # probes read the full gradient
            i += n
        self.t += 1
        if self.emit is not None and self.t % self.logk == 0:
            self.emit('hybrid', dict(top_norm=float(top.norm()), bulk_norm=float(bulk.norm()), soap_top_norm=float((dS - bulk).norm()),
                                     grad_top_share=float(cg @ cg / (self.g @ self.g))), step)
        del self.w0, self.g, self.gc
