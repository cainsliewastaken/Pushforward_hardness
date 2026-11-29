#!/usr/bin/env python
"""Capped L2 best step: SLSQP with one smooth constraint r_u(d) <= 1 per source (72)."""
import numpy as np, sys
from scipy import optimize as so
import l2proj as Q
Bm = Q.Bm; t = Q.t; say = t.say; P = t.P; theta = t.theta; Jg = Q.Jg; sources = Q.sources
NS = Bm.NS; rng = np.random.default_rng(41)
cache = {}
def allr(x):
    k = x.tobytes()
    if k not in cache:
        cache.clear()
        r, gr, ids = sources(x)
        R = np.zeros(NS); G = np.zeros((NS, P)); R[ids] = r; G[ids] = gr
        cache[k] = (R, G)
    return cache[k]
cons = [dict(type='ineq', fun=lambda x: 1 - allr(x)[0], jac=lambda x: -allr(x)[1])]
J = Bm.J
d_un, _ = t.minimise(J, np.zeros(P), iters=1500)
starts = {'toward unconstrained min': d_un * 0.9 / Q.rmax(d_un), 'tiny random': rng.normal(size=P) * 1e-3,
          'random dir 1': rng.normal(size=P), 'random dir 2': rng.normal(size=P)}
sols = []
for name, x0 in starts.items():
    rm = Q.rmax(x0)
    if rm > 0.9: x0 = x0 * 0.9 / rm
    it = [0]
    def cb(x):
        it[0] += 1
        if it[0] % 10 == 0:
            say(f"   [{name}] it {it[0]}: J = {Jg(x)[0]:.10e}, max r_u = {allr(x)[0].max():.6f}")
    res = so.minimize(lambda x: Jg(x)[0], x0, jac=lambda x: Jg(x)[1], method='SLSQP', constraints=cons,
                      callback=cb, options=dict(ftol=1e-14, maxiter=300))
    x = res.x
    L, g, mu, rs, r, A, ids = Q.kkt(x)
    say(f"   [{name}] final: J = {L:.10e}, |d| = {np.linalg.norm(x):.5f}, max r_u = {r.max():.7f}, output root test rho = "
        f"{t.rho(x, 80):.4f}, |grad J| = {np.linalg.norm(g):.3e}, T47 residual |grad J + sum mu grad r|/|grad J| = "
        f"{np.linalg.norm(rs)/np.linalg.norm(g):.3e}, nu = sum mu = {mu.sum():.5e} vs -grad J . d = {-g @ x:.5e}, "
        f"active {len(A)}, mu = {np.round(mu, 6)}  [{res.message}; {res.nit} it]")
    sols.append((L, x, name))
sols.sort(key=lambda s: s[0]); Lc, dc, _ = sols[0]
say("J minus best / distance to best: " + ", ".join(f"{s[2]}: {s[0]-Lc:+.2e} / {np.linalg.norm(s[1]-dc):.2e}" for s in sols))
for k in range(3):
    Os = [t.rand_orth(t.dm) for _ in range(4)]
    dr = t.rot_copy(theta + dc, Os) - theta; rr = Q.rmax(dr)
    say(f"rotated copy {k}: J diff = {Jg(dr)[0]-Lc:+.1e}, max r_u = {rr:.3f} -> {'in R: tied' if rr < 1 else 'outside R: not a competitor'}")
np.save('l2_dcap.npy', dc); say("done")
