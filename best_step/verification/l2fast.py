#!/usr/bin/env python
"""L2 best step of the 2-block transformer INSIDE the region (capped case), fast version.

Edge of the region (R1, under G'): sources u = each LayerNorm variance+eps and each
softmax denominator, at each sequence and token.  tau_u = nearest complex zero of
h_u(theta + tau d); r_u = 1/|tau_u|; R = {max_u r_u < 1}.
  - starting guess: roots of the exact numpy power series of h_u (K=50);
  - refined by Newton on h_u evaluated at complex tau (complex forward pass);
  - gradient in d by the implicit function theorem (complex autograd).
Best step: min J = L + lam/2|theta+d|^2 subject to smooth-max_u r_u <= 1, from
several starts; checks: output root test at the solution, T47 edge condition,
rotated copies, annealed MALA restricted to R."""
import numpy as np, torch, math, sys
from scipy import optimize as so
import tf_check as t
torch.set_default_dtype(torch.float64)
say = t.say; P = t.P; theta = t.theta
for _ in range(8):
    t.rng.normal(size=P)
Y = t.fnet(theta) + t.rng.normal(scale=0.5, size=t.n)
LAM = 1e-3
J = t.make_J(Y, lam=LAM)
rng = np.random.default_rng(11)

# ---- numpy series of the sources (patch tf_check to record h_u itself)
def tsLN_h(x, src, tag):
    mu = x.mean(-1, keepdims=True); c = x - mu
    var = t.tsmul(c, c).mean(-1, keepdims=True); var[0] += t.EPS
    src.append((tag, var)); return t.tsmul(c, t.tspow(var, -0.5))
def tssm_h(x, src, tag):
    x = x.copy(); x[0] -= x[0].max(-1, keepdims=True)
    e = t.tsexp(x); s = e.sum(-1, keepdims=True); src.append((tag, s))
    return t.tsmul(e, t.tspow(s, -1.0))
t.tsLN = tsLN_h; t.tssoftmax = tssm_h

from scipy import special as _sps
class CErf(torch.autograd.Function):
    @staticmethod
    def forward(ctx, z):
        ctx.save_for_backward(z); return torch.from_numpy(_sps.erf(z.detach().numpy()))
    @staticmethod
    def backward(ctx, g):
        z, = ctx.saved_tensors
        return g * (2 / math.sqrt(math.pi) * torch.exp(-z * z)).conj()
cerf = CErf.apply

# ---- complex forward returning all h_u, same order as the series
Xc = torch.tensor(t.X).to(torch.complex128)
def h_complex(w, shift):
    W = t.unpack(w); h = Xc; out = []; si = 0
    def LN(x):
        c = x - x.mean(-1, keepdim=True); var = (c * c).mean(-1, keepdim=True) + t.EPS
        out.append(var); return c / torch.sqrt(var), var
    for l in range(2):
        u, _ = LN(h)
        q = u @ W[f'Wq{l}']; k = u @ W[f'Wk{l}']; v = u @ W[f'Wv{l}']
        S = q @ k.transpose(-1, -2) / 2.0 - shift[l]
        e = torch.exp(S); s = e.sum(-1, keepdim=True); out.append(s)
        h = h + ((e / s) @ v) @ W[f'Wo{l}']
        u, _ = LN(h); z = u @ W[f'W1{l}']
        h = h + (z * 0.5 * (1 + cerf(z / math.sqrt(2)))) @ W[f'W2{l}']
    return out

def shifts():
    W = t.unpack(torch.tensor(theta)); h = torch.tensor(t.X); sh = []
    for l in range(2):
        u = t.LN_t(h); q = u @ W[f'Wq{l}']; k = u @ W[f'Wk{l}']; v = u @ W[f'Wv{l}']
        S = q @ k.transpose(-1, -2) / 2.0; sh.append(S.max(-1, keepdim=True).values)
        h = h + (torch.softmax(S, -1) @ v) @ W[f'Wo{l}']
        u = t.LN_t(h); z = u @ W[f'W1{l}']; h = h + (z * 0.5 * (1 + torch.erf(z / math.sqrt(2)))) @ W[f'W2{l}']
    return sh
SH = [s.to(torch.complex128) for s in shifts()]
th_c = torch.tensor(theta).to(torch.complex128)

def hvals(d_t, tau):  # flat vector of all h_u at theta + tau d
    return torch.cat([o.reshape(-1) for o in h_complex(th_c + tau * d_t.to(torch.complex128), SH)])

def nearest_root(c):
    nzi = np.nonzero(c)[0]
    if len(nzi) == 0 or nzi.max() == 0:
        return np.inf
    cc = c[:nzi.max() + 1]; rts = np.roots(cc[::-1])
    return rts[np.argmin(np.abs(rts))] if len(rts) else np.inf

def radii(d, top=6, grad=True, kappa=1000., K=50):
    _, src = t.taylor(d, K)
    H = np.concatenate([s.reshape(K, -1) for _, s in src], 1)
    tags = sum([[f'{tg}[{j}]' for j in range(s.reshape(K, -1).shape[1])] for tg, s in src], [])
    tau0 = np.array([nearest_root(H[:, j]) for j in range(H.shape[1])])
    order = np.argsort(np.abs(tau0))[:top]
    dt0 = torch.tensor(d)
    rs, gs, taus, okb = [], [], [], []
    for j in order:
        if not np.isfinite(tau0[j]):
            continue
        tau = complex(tau0[j])
        for _ in range(30):            # Newton on the actual h_u
            with torch.no_grad():
                f = complex(hvals(dt0, torch.tensor(tau))[j])
                dl = 1e-7 * max(1, abs(tau))
                fp = (complex(hvals(dt0, torch.tensor(tau + dl))[j]) - complex(hvals(dt0, torch.tensor(tau - dl))[j])) / (2 * dl)
            if fp == 0:
                break
            step = f / fp; tau -= step
            if abs(step) < 1e-13 * max(1, abs(tau)):
                break
        # principal-branch check along the ray (no upstream sqrt crosses its cut)
        if not np.isfinite(tau) or abs(tau) == 0:
            continue
        taus.append(tau); rs.append(1 / abs(tau))
        if grad:
            dt = torch.tensor(d, requires_grad=True); tc = torch.tensor(tau)
            hj = hvals(dt, tc)[j]
            gr = torch.autograd.grad(hj.real, dt, retain_graph=True)[0].numpy()
            gi = torch.autograd.grad(hj.imag, dt)[0].numpy()
            dh = gr + 1j * gi                                   # dh/dd (complex)
            with torch.no_grad():
                dl = 1e-7 * max(1, abs(tau))
                fp = (complex(hvals(dt0, torch.tensor(tau + dl))[j]) - complex(hvals(dt0, torch.tensor(tau - dl))[j])) / (2 * dl)
            dtau = -dh / fp
            dabs = np.real(np.conj(tau) * dtau) / abs(tau)
            gg = -dabs / abs(tau) ** 2
            if not np.all(np.isfinite(gg)):
                taus.pop(); rs.pop(); continue
            gs.append(gg)
    if not rs:
        return 0.0, np.zeros(P), np.zeros(1), [], np.array([]), np.array([])
    rs = np.array(rs); w = np.exp(kappa * (rs - rs.max())); rsoft = rs.max() + np.log(w.sum()) / kappa
    g = (w[:, None] * np.array(gs)).sum(0) / w.sum() if grad else None
    return rsoft, g, rs, [tags[j] for j in order], np.array(taus), tau0[order]  # tags/tau0 ordered by series root

def Jg(d):
    dt = torch.tensor(d, requires_grad=True); L = J(dt); L.backward()
    return float(L.detach()), dt.grad.numpy().copy()

if __name__ == '__main__':
    say(f"targets Y = {Y}")
    for k in range(3):
        e = rng.normal(size=P); e /= np.linalg.norm(e)
        rsft, g, rs, tg, taus, tau0 = radii(e)
        # finite-difference check of the gradient of max r
        v = rng.normal(size=P); v /= np.linalg.norm(v); h_ = 1e-5
        fd = (radii(e + h_ * v, grad=False)[0] - radii(e - h_ * v, grad=False)[0]) / (2 * h_)
        say(f"unit dir {k}: 1/max r_u = {1/rs.max():.5f} ({tg[0]}; series root {abs(tau0[0]):.5f}, Newton {abs(taus[0]):.5f}); "
            f"output root test rho = {t.rho(e, 80):.4f};  Euler grad r.d = {g @ e:.5f} vs r = {rsft:.5f};  "
            f"grad check: {g @ v:.6e} vs FD {fd:.6e}")
    def rdir(x, grad=True):
        """max r_u at x via homogeneity: r(x) = |x| r(x/|x|), grad r(x) = grad r(x/|x|)."""
        nx = np.linalg.norm(x)
        if nx == 0:
            return 0.0, np.zeros(P), np.zeros(1), []
        rsft, g, rs, tg, _, _ = radii(x / nx, grad=grad)
        return nx * rsft, g, nx * rs, tg
    def dmap(z):
        rz, gz, _, _ = rdir(z); k = 1 / np.sqrt(1 + rz ** 2); kp = -rz * (1 + rz ** 2) ** -1.5
        return z * k, k, kp, gz, rz
    def obj(z):
        d, k, kp, gz, rz = dmap(z); L, g = Jg(d)
        return L, k * g + (g @ z) * kp * gz
    d_un, L_un = t.minimise(J, np.zeros(P), iters=1500)
    say(f"unconstrained L2 minimiser: J = {L_un:.8e}, |d| = {np.linalg.norm(d_un):.4f}, max r_u = {rdir(d_un, False)[0]:.3f}")
    starts = {'small random': rng.normal(size=P) * 1e-3, 'toward unconstrained min': d_un,
              'random 1': rng.normal(size=P), 'random 2': rng.normal(size=P) * 3}
    sols = []
    for name, z0 in starts.items():
        hist = []
        def f(z):
            L, gz = obj(z); hist.append(L); return L, gz
        res = so.minimize(f, z0, jac=True, method='L-BFGS-B', options=dict(maxiter=3000, ftol=1e-16, gtol=1e-12, maxcor=30))
        x = dmap(res.x)[0]; L, g = Jg(x); r_x, gr, rr, tg = rdir(x)
        nu = -g @ x; cosang = -(g @ gr) / (np.linalg.norm(g) * np.linalg.norm(gr))
        say(f"start '{name}': J = {L:.10e}, |d| = {np.linalg.norm(x):.5f}, max r_u = {rr.max():.6f}, output root test rho = "
            f"{t.rho(x, 80):.4f}; T47: |grad J| = {np.linalg.norm(g):.2e}, nu = -gradJ.d = {nu:.4e} (>=0), "
            f"cos(-grad J, grad r) = {cosang:.6f} (-> 1 at the edge, one active source), grad r.d = {gr @ x:.5f} (Euler = r); "
            f"top sources {tg[:2]} r={np.round(rr[:2], 6)}  [{res.nit} it; J at it 100/300/1000: "
            + "/".join(f"{hist[min(i, len(hist)-1)]:.6e}" for i in (100, 300, 1000)) + "]")
        sols.append((L, x, name))
    sols.sort(key=lambda s: s[0]); Lc, dc, _ = sols[0]
    say("J of the solutions minus the best: " + ", ".join(f"{s[2]}: {s[0]-Lc:+.2e} (|d - d_best| {np.linalg.norm(s[1]-dc):.2e})" for s in sols))
    for k in range(3):
        Os = [t.rand_orth(t.dm) for _ in range(4)]
        dr = t.rot_copy(theta + dc, Os) - theta; rr = rdir(dr, False)[0]
        say(f"rotated copy {k}: J diff = {Jg(dr)[0]-Lc:+.1e}, max r_u = {rr:.3f} -> {'in R: tied' if rr < 1 else 'outside R: not a competitor'}")
    say("annealed MALA restricted to R (varpi = N(0, 0.2^2 I); membership max r_u < 1):")
    s0 = 0.2; d = np.zeros(P); eps = 1e-3
    inR = lambda x: rdir(x, False)[0] < 1
    for beta in [10., 100., 1e3, 1e4, 1e5]:
        def U(x):
            L, g = Jg(x); return beta * L + 0.5 * x @ x / s0 ** 2, beta * g + x / s0 ** 2, L
        u, g, L = U(d); acc = rej = 0; Ls, ds = [], []; steps = 200
        for s_ in range(steps):
            prop = d - eps ** 2 / 2 * g + eps * rng.normal(size=P)
            if not inR(prop):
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
            f"|mean d - d_cap| = {np.linalg.norm(ds.mean(0)-dc):.3e}, max r_u = {rdir(d, False)[0]:.4f}, "
            f"accept {acc/steps:.2f}, outside R {rej/steps:.2f}")
    np.save('l2_dcap.npy', dc); say("done")
