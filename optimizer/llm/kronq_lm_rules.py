"""TEST (2026-10-16, Swin chat): trust-weighted inverse-curvature allocations in KronQ's basis, from the literature.
kronq_lm.py and kronq_main.py are not edited. Every rule uses the same momentum m (b1, bias-corrected) and the same second moment v
(b2 = 0.95, kept in L.u in fp32 and carried across basis refreshes by KronQLM's squared-overlap transport), and differs only in the
per-mode weight w applied to m; each layer's step is then rescaled to the norm of the Adam step m_hat / (sqrt(v_hat) + eps), so the
rules compare ALLOCATIONS at equal step size:
   adam     w = 1 / (sqrt(v) + eps)                         (reference; the step itself is not rescaled)
   ekfac    w = 1 / (v + d mean(v))                         data-measured per-mode curvature, full inverse, damped (EKFAC-style)
   kfac     w = 1 / (lam / lam_med + rho)                   Kronecker curvature, damped inverse (K-FAC-style), rho = --rule_rho
   shampoo  w = (lam / lam_med) ^ (-1/4)                    fractional power of the Kronecker curvature (Shampoo's per-side -1/4)
   trunc    w = adam's weight, times (lam_q90 / lam) on the top decile only (full inverse inside the trusted stiff subspace)
lam = s_i a_j (KronQ's factor eigenvalues; only ratios are used), live modes only (lam > reltol max).
Single process only."""
import math, torch
import kronq_lm as KL
from kronq_lm import KronQLM


class KronQRule(KronQLM):
    def __init__(self, *args, rule='adam', b2=0.95, eps=1e-8, rho=1.0, damp=1e-3, **kw):
        super().__init__(*args, **kw)
        assert rule in ('adam', 'ekfac', 'kfac', 'shampoo', 'trunc'), rule
        self.rule, self.b2, self.eps, self.rho, self.damp = rule, b2, eps, rho, damp
        for L in self.layers: L.u = torch.zeros_like(L.u, dtype=torch.float32)      # v lives in u, fp32

        def upd(g, C, u, r_, c_, has_prev, Se, Ae, lr_t, lam_scale, b1, beta_u, u_clamp, reltol):
            lam = Se[:, None] * Ae[None, :]; live = lam > reltol * lam.max()
            C.mul_(b1).add_(g.to(C.dtype), alpha=1 - b1); gf = g.float()
            u.mul_(self.b2).addcmul_(gf, gf, value=1 - self.b2)
            t = max(self.t, 1); m = C.float() / (1 - b1 ** t); v = u / (1 - self.b2 ** t)
            Dadam = torch.where(live, m / (v.sqrt() + self.eps), torch.zeros_like(m))
            if self.rule == 'adam': return Dadam
            lv = lam[live]
            if self.rule == 'ekfac':
                w = 1.0 / (v + self.damp * v[live].mean())
            elif self.rule in ('kfac', 'shampoo'):
                med = lv[torch.randperm(lv.numel(), device=lv.device)[:200000]].median()
                rel = (lam / med).clamp_min(1e-30)
                w = 1.0 / (rel + self.rho) if self.rule == 'kfac' else rel ** -0.25
            else:   # trunc
                q90 = torch.quantile(lv[torch.randperm(lv.numel(), device=lv.device)[:200000]].float(), 0.9)
                w = (1.0 / (v.sqrt() + self.eps)) * torch.where(lam >= q90, q90 / lam.clamp_min(1e-30), torch.ones_like(lam))
            D = torch.where(live, m * w, torch.zeros_like(m))
            return D * (Dadam.norm() / (D.norm() + 1e-30))
        self._upd = upd

    def _push(self, L, g):                     # the adaptive-refresh criterion uses the Adam push (as KronQAdam)
        t = max(self.t, 1); return (L.C.float() / (1 - self.h['b1'] ** t)) / ((L.u / (1 - self.b2 ** t)).sqrt() + self.eps)

    def step(self, lr=None):
        prev = KL._update_c; KL._update_c = self._upd
        try: super().step(lr)
        finally: KL._update_c = prev
