#!/usr/bin/env python
"""L2 best step of the 2-block transformer inside the region, by an interior-point barrier.

R = {r_u(d) < 1 for every source u} (R1 under G'; sources: 48 LayerNorm variances+eps,
24 softmax denominators).  r_u = 1/|tau_u|, tau_u the nearest complex zero of h_u along d
(series roots for the guess, batched Newton on the complex network, implicit-function
gradient).  Minimise J(d) - mu sum_u log(1 - r_u(d)) for mu -> 0 (L-BFGS); the multipliers
lambda_u = mu/(1 - r_u) give the T47 edge condition grad J = -sum lambda_u grad r_u and
nu = sum lambda_u = -grad J . d.  Then: several starts, rotated copies, MALA restricted to R."""
import numpy as np, torch, math, sys
from scipy import optimize as so
import l2fast as F
t = F.t; say = t.say; P = t.P; theta = t.theta; J = F.J; Jg = F.Jg
torch.set_default_dtype(torch.float64)
rng = np.random.default_rng(21)
Xc = F.Xc; SH = F.SH; th_c = F.th_c; cerf = F.cerf


def H_batch(dB, tauB, stop=99):
    """h_u for every source, at theta + tau_b d_b for each batch row b: (B, 72) complex."""
    w = th_c + tauB[:, None] * dB.to(torch.complex128)
    W = t.unpack(w); B = w.shape[0]
    h = Xc.expand(B, *Xc.shape); out = []
    def LN(x):
        c = x - x.mean(-1, keepdim=True); var = (c * c).mean(-1, keepdim=True) + t.EPS
        out.append(var.reshape(B, -1)); return c / torch.sqrt(var)
    for l in range(2):
        u = LN(h)
        if len(out) > stop: return torch.cat(out, 1)
        q = u @ W[f'Wq{l}'][:, None]; k = u @ W[f'Wk{l}'][:, None]; v = u @ W[f'Wv{l}'][:, None]
        S = q @ k.transpose(-1, -2) / 2.0 - SH[l]
        e = torch.exp(S); s = e.sum(-1, keepdim=True); out.append(s.reshape(B, -1))
        if len(out) > stop: return torch.cat(out, 1)
        h = h + ((e / s) @ v) @ W[f'Wo{l}'][:, None]
        u = LN(h)
        if len(out) > stop: return torch.cat(out, 1)
        z = u @ W[f'W1{l}'][:, None]
        h = h + (z * 0.5 * (1 + cerf(z / math.sqrt(2)))) @ W[f'W2{l}'][:, None]
    return torch.cat(out, 1)


NS = 72
IDX = torch.arange(NS)


def sources(d, grad=True):
    """r_u (valid sources) and their gradients at d."""
    if not np.any(d):
        return np.zeros(0), np.zeros((0, P)), np.zeros(0, int)
    nd = np.linalg.norm(d)
    _, src = t.taylor(d / nd, 50)
    Hs = np.concatenate([s.reshape(50, -1) for _, s in src], 1)
    tau = np.array([F.nearest_root(Hs[:, j]) if np.all(np.isfinite(Hs[:, j])) else np.inf for j in range(NS)], dtype=complex) / nd
    ok = np.isfinite(tau)
    dt = torch.tensor(d)
    tau_t = torch.tensor(np.where(ok, tau, 1.0))
    with torch.no_grad():
        for _ in range(40):
            dB = dt.expand(NS, P)
            f = H_batch(dB, tau_t)[IDX, IDX]
            dl = 1e-7 * torch.clamp(tau_t.abs(), min=1.0)
            fp = (H_batch(dB, tau_t + dl)[IDX, IDX] - H_batch(dB, tau_t - dl)[IDX, IDX]) / (2 * dl)
            step = f / fp; step[~torch.isfinite(step)] = 0
            tau_t = tau_t - step
            if float(step.abs().max()) < 1e-13:
                break
        dl = 1e-7 * torch.clamp(tau_t.abs(), min=1.0)
        fp = (H_batch(dt.expand(NS, P), tau_t + dl)[IDX, IDX] - H_batch(dt.expand(NS, P), tau_t - dl)[IDX, IDX]) / (2 * dl)
    tau = tau_t.numpy(); fpn = fp.numpy()
    ok &= np.isfinite(tau) & (np.abs(tau) > 0) & np.isfinite(fpn) & (np.abs(fpn) > 0)
    ids = np.nonzero(ok)[0]
    r = 1 / np.abs(tau[ids])
    if not grad:
        return r, None, ids
    tau_g = tau_t.clone(); bad = torch.tensor(~ok); tau_g[bad] = 0
    def G(dd):
        parts = []
        for s_ in range(6):
            sl = slice(12 * s_, 12 * s_ + 12)
            hh = H_batch(dd.expand(12, P), tau_g[sl], stop=s_)[torch.arange(12), 12 * s_ + torch.arange(12)]
            parts.append(hh)
        hh = torch.cat(parts)
        return torch.cat([hh.real, hh.imag])
    Jac = torch.autograd.functional.jacobian(G, dt, vectorize=True).numpy()
    dh = Jac[:NS] + 1j * Jac[NS:]
    dtau = -dh[ids] / fpn[ids][:, None]
    ta = tau[ids][:, None]
    gr = -np.real(np.conj(ta) * dtau) / np.abs(ta) ** 3
    keep = np.all(np.isfinite(gr), 1)
    return r[keep], gr[keep], ids[keep]


def barrier(d, mu):
    L, g = Jg(d); r, gr, _ = sources(d)
    if np.any(r >= 1):
        return 1e6, np.zeros(P)
    return L - mu * np.sum(np.log1p(-r)), g + mu * (gr / (1 - r)[:, None]).sum(0)


if __name__ == '__main__':
    say(f"targets Y = {F.Y}")
    d = rng.normal(size=P) * 0.5 / np.sqrt(P)
    r, gr, ids = sources(d)
    v = rng.normal(size=P); v /= np.linalg.norm(v); h_ = 1e-6
    rp, _, ip = sources(d + h_ * v, False); rm, _, im = sources(d - h_ * v, False)
    common = np.intersect1d(np.intersect1d(ids, ip), im)
    fd = np.array([(rp[list(ip).index(j)] - rm[list(im).index(j)]) / (2 * h_) for j in common[:5]])
    an = np.array([gr[list(ids).index(j)] @ v for j in common[:5]])
    say(f"sources found: {len(ids)} of {NS}; max r_u = {r.max():.4f}; output root test 1/rho = {1/t.rho(d, 80):.4f}; "
        f"gradient check (5 sources): max |analytic - FD| = {np.abs(an-fd).max():.1e} (values ~{np.abs(fd).max():.2e}); "
        f"Euler grad r_u . d = r_u: max dev {np.abs(gr @ d - r).max():.1e}")
    d_un, L_un = t.minimise(J, np.zeros(P), iters=1500)
    r_un = 1 / F.radii(d_un / np.linalg.norm(d_un), grad=False)[2].max() / np.linalg.norm(d_un)
    starts = {'tiny random': rng.normal(size=P) * 1e-3 / np.sqrt(P), 'toward unconstrained min': d_un * 0.9 * r_un,
              'random 1': rng.normal(size=P) * 0.3 / np.sqrt(P), 'random 2': rng.normal(size=P) * 0.6 / np.sqrt(P)}
    sols = []
    for name, x in starts.items():
        for mu in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7]:
            res = so.minimize(barrier, x, args=(mu,), jac=True, method='L-BFGS-B',
                              options=dict(maxiter=2000, ftol=1e-16, gtol=1e-10, maxcor=30))
            x = res.x
        L, g = Jg(x); r, gr, ids = sources(x)
        lam = mu / (1 - r); resid = g + (lam[:, None] * gr).sum(0)
        nu = lam.sum(); act = np.argsort(-r)[:3]
        say(f"start '{name}': J = {L:.10e}, |d| = {np.linalg.norm(x):.5f}, max r_u = {r.max():.7f}, output root test rho = "
            f"{t.rho(x, 80):.4f}; |grad J| = {np.linalg.norm(g):.3e}; T47: |grad J + sum lambda grad r| = {np.linalg.norm(resid):.2e}, "
            f"nu = sum lambda = {nu:.5e} vs -grad J . d = {-g @ x:.5e}; active (r, lambda): "
            + ", ".join(f"({r[a]:.6f}, {lam[a]:.2e})" for a in act) + f"  [{res.nit} it last mu]")
        sols.append((L, x, name))
    sols.sort(key=lambda s: s[0]); Lc, dc, _ = sols[0]
    say("J minus best, and distance to the best: " + ", ".join(f"{s[2]}: {s[0]-Lc:+.2e} / {np.linalg.norm(s[1]-dc):.2e}" for s in sols))
    for k in range(3):
        Os = [t.rand_orth(t.dm) for _ in range(4)]
        dr = t.rot_copy(theta + dc, Os) - theta; rr = sources(dr, False)[0].max()
        say(f"rotated copy {k}: J diff = {Jg(dr)[0]-Lc:+.1e}, max r_u = {rr:.3f} -> {'in R: tied' if rr < 1 else 'outside R: not a competitor'}")
    say("annealed MALA restricted to R, varpi = N(0, 0.05^2 I):")
    s0 = 0.05; d = np.zeros(P); eps = 1e-3
    for beta in [10., 100., 1e3, 1e4, 1e5]:
        def U(x):
            L, g = Jg(x); return beta * L + 0.5 * x @ x / s0 ** 2, beta * g + x / s0 ** 2, L
        u, g, L = U(d); acc = rej = 0; Ls, ds = [], []; steps = 200
        for s_ in range(steps):
            prop = d - eps ** 2 / 2 * g + eps * rng.normal(size=P)
            rr = sources(prop, False)[0]
            if len(rr) and rr.max() >= 1:
                rej += 1; ok = False
            else:
                up, gp, Lp = U(prop)
                lf = -np.sum((prop - d + eps ** 2 / 2 * g) ** 2) / (2 * eps ** 2)
                lb = -np.sum((d - prop + eps ** 2 / 2 * gp) ** 2) / (2 * eps ** 2)
                ok = np.log(rng.uniform()) < u - up + lb - lf
                if ok:
                    d, u, g, L = prop, up, gp, Lp
            acc += ok
            if s_ % 10 == 9:
                eps *= 1.15 if acc / (s_ + 1) > 0.57 else 0.87
            if s_ >= steps // 2:
                Ls.append(L); ds.append(d.copy())
        ds = np.array(ds)
        say(f"   beta={beta:7.0e}: E[J]-J_cap = {np.mean(Ls)-Lc:+.3e}, min sample J - J_cap = {np.min(Ls)-Lc:+.3e}, "
            f"|mean d - d_cap| = {np.linalg.norm(ds.mean(0)-dc):.3e}, max r_u = {sources(d, False)[0].max():.4f}, "
            f"accept {acc/steps:.2f}, outside R {rej/steps:.2f}")
    np.save('l2_dcap.npy', dc); say("done")
