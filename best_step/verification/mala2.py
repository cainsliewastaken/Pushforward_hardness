"""Annealed MALA for the T49 measure with varpi = N(0, s0^2 I) (any positive density is
allowed; it drops out of the limit but sets what finite beta sees).  Squared error,
no penalty (J* = 0, attained inside D at |d| = 0.069); cross-entropy no penalty along
the readout (J* = 0, not attained)."""
import numpy as np, torch, sys
import tf_check as t
say = t.say; P = t.P; theta = t.theta
for _ in range(8):
    t.rng.normal(size=P)
f0 = t.fnet(theta)
Y = f0 + t.rng.normal(scale=0.5, size=t.n)
rng = np.random.default_rng(5)


def mala(J, betas, steps, s0):
    d = np.zeros(P); eps = 1e-3
    def U(x, beta):
        xt = torch.tensor(x, requires_grad=True); L = J(xt)
        u = beta * L + 0.5 * (xt ** 2).sum() / s0 ** 2; u.backward()
        return float(u.detach()), xt.grad.numpy().copy(), float(L.detach())
    for beta in betas:
        u, g, L = U(d, beta); acc = rej = 0; Ls = []
        for s in range(steps):
            prop = d - eps ** 2 / 2 * g + eps * rng.normal(size=P)
            if not t.inD(prop):
                rej += 1; ok = False
            else:
                up, gp, Lp = U(prop, beta)
                lf = -np.sum((prop - d + eps ** 2 / 2 * g) ** 2) / (2 * eps ** 2)
                lb = -np.sum((d - prop + eps ** 2 / 2 * gp) ** 2) / (2 * eps ** 2)
                ok = np.log(rng.uniform()) < u - up + lb - lf
                if ok:
                    d, u, g, L = prop, up, gp, Lp
            acc += ok
            if s % 10 == 9:
                eps *= 1.15 if acc / (s + 1) > 0.57 else 0.87
            if s >= steps // 2:
                Ls.append(L)
        say(f"   s0={s0}  beta={beta:7.0e}  E[J]={np.mean(Ls):.3e}  |d|={np.linalg.norm(d):.4f}  rho(d)={t.rho(d):.3f}  "
            f"accept {acc/steps:.2f}  rejected outside D {rej/steps:.2f}")
    return d


say("=== squared error, no penalty, J* = 0 (zero-loss step inside D at |d| = 0.069) ===")
for s0 in [0.05, 0.2]:
    mala(t.make_J(Y), [1, 10, 100, 1e3, 1e4, 1e5, 1e6], 300, s0)
say("=== cross-entropy, no penalty (J* = 0, not attained; readout run-off stays in D) ===")
Yc = (f0 + t.rng.normal(scale=0.5, size=t.n) > np.median(f0)).astype(float)
if Yc.min() == Yc.max():
    Yc[0] = 1 - Yc[0]
say(f"labels {Yc}")
d = mala(t.make_J(Yc, 'ce'), [1, 10, 100, 1e3, 1e4, 1e5], 300, 0.2)
W = t.unpack(theta + d)
say(f"   |wout| at the end = {np.linalg.norm(W['wout']):.3f} (theta: {np.linalg.norm(t.unpack(theta)['wout']):.3f})")
say("done")
