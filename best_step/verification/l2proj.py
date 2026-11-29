#!/usr/bin/env python
"""Capped L2 best step of the 2-block transformer: projected gradient on the edge of R.

Edge: max_u r_u(d) = 1 (R1 under G').  Homogeneity r_u(s d) = s r_u(d) gives an exact
retraction to the edge, d -> d / max_u r_u(d).  Each iteration: near-active sources A
(r_u > 1 - 1e-3 at the edge); multipliers mu >= 0 from NNLS of -grad J on {grad r_u};
direction v = -(grad J + sum mu_u grad r_u) (the tangential part); step + retraction,
backtracking on J.  T47 residual |grad J + sum mu grad r| / |grad J| -> 0 at a capped
best step, with nu = sum mu = -grad J . d (Euler).  The interior is checked too: J is
compared with the best interior point found by descent kept inside R."""
import numpy as np, torch, sys
from scipy import optimize as so
import l2bar as Bm
t = Bm.t; say = t.say; P = t.P; theta = t.theta; Jg = Bm.Jg; sources = Bm.sources
rng = np.random.default_rng(31)


def rmax(d):
    r, _, _ = sources(d, False)
    return r.max() if len(r) else 0.0


def edge(d):
    rm = rmax(d)
    return d / rm if rm >= 1 else d


def kkt(d):
    L, g = Jg(d); r, gr, ids = sources(d)
    if len(r) == 0 or r.max() < 1 - 1e-3:
        return L, g, np.zeros(0), g, (r if len(r) else np.zeros(1)), np.zeros(0, int), ids
    A = np.nonzero(r > r.max() - 1e-3)[0]
    G = gr[A].T                                   # P x |A|
    mu, _ = so.nnls(G, -g)
    res = g + G @ mu
    return L, g, mu, res, r, A, ids


def run(d, name, iters=400):
    rm = rmax(d); d = d / rm if rm > 0 else d; s = 1e-2; L = Jg(d)[0]
    for it in range(iters):
        L, g, mu, res, r, A, ids = kkt(d)
        rel = np.linalg.norm(res) / np.linalg.norm(g)
        if it % 25 == 0:
            say(f"   [{name}] it {it:4d}: J = {L:.10e}, T47 residual = {rel:.3e}, |A| = {len(A)}, nu = sum mu = {mu.sum():.4e} "
                f"(-grad J . d = {-g @ d:.4e}), step {s:.1e}")
        if rel < 1e-6:
            break
        v = -res; ok = False
        while s > 1e-12:
            dn = edge(d + s * v); Ln = Jg(dn)[0]
            if Ln < L - 1e-4 * s * (v @ v):
                d, ok = dn, True; s *= 1.5; break
            s *= 0.5
        if not ok:
            break
    L, g, mu, res, r, A, ids = kkt(d)
    say(f"   [{name}] final: J = {L:.10e}, |d| = {np.linalg.norm(d):.5f}, max r_u = {r.max():.7f}, output root test rho = "
        f"{t.rho(d, 80):.4f}, T47 residual = {np.linalg.norm(res)/np.linalg.norm(g):.3e}, nu = {mu.sum():.5e} vs "
        f"-grad J . d = {-g @ d:.5e}, active sources {len(A)} (mu: {np.round(mu, 6)}), {it} it")
    return L, d


if __name__ == '__main__':
    J = Bm.J
    d_un, L_un = t.minimise(J, np.zeros(P), iters=1500)
    g0 = Jg(rng.normal(size=P) * 1e-6)[1]
    starts = {'toward unconstrained min': d_un, 'along -grad J(0)': -g0,
              'random dir 1': rng.normal(size=P), 'random dir 2': rng.normal(size=P)}
    sols = []
    for name, x in starts.items():
        sols.append((*run(x, name), name))
    sols.sort(key=lambda s_: s_[0]); Lc, dc, _ = sols[0]
    say("J minus best / distance to best: " + ", ".join(f"{s_[2]}: {s_[0]-Lc:+.2e} / {np.linalg.norm(s_[1]-dc):.2e}" for s_ in sols))
    # interior: descent that never leaves R, from 0 and from inside points near the best edge point
    for name, x0 in [('interior descent from 0', rng.normal(size=P) * 1e-4), ('interior descent from 0.9 d_cap', 0.9 * dc)]:
        d = x0; s = 1e-2
        for it in range(600):
            L, g = Jg(d)
            while s > 1e-12:
                dn = d - s * g
                if rmax(dn) < 1 and Jg(dn)[0] < L:
                    d = dn; s *= 1.5; break
                s *= 0.5
            if s <= 1e-12:
                break
        say(f"   {name}: J = {Jg(d)[0]:.10e} (J_cap {Lc:.10e}), max r_u = {rmax(d):.5f}, {it} it")
    for k in range(3):
        Os = [t.rand_orth(t.dm) for _ in range(4)]
        dr = t.rot_copy(theta + dc, Os) - theta; rr = rmax(dr)
        say(f"rotated copy {k}: J diff = {Jg(dr)[0]-Lc:+.1e}, max r_u = {rr:.3f} -> {'in R: tied' if rr < 1 else 'outside R: not a competitor'}")
    np.save('l2_dcap.npy', dc); say("done")
