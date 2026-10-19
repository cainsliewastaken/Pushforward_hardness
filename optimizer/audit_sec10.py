"""Independent checks of STABLE_PER_MODE_OPTIMIZER.md section 10 (fork audit, 2026-10-18). CPU only."""
import numpy as np, sympy as sp
from numpy.polynomial import chebyshev as C

def resid(nu, mu, Lam, d):                                            # 10.2: nonnegative shifted Chebyshev residual, r(0) = 1
    l = lambda v: (Lam + 2 * mu - 2 * v) / Lam                        # [mu, Lam + mu] -> [1, -1]
    T = lambda x: np.cosh(d * np.arccosh(x)) if x >= 1 else (np.cos(d * np.arccos(x)) if x >= -1 else (-1) ** d * np.cosh(d * np.arccosh(-x)))
    T0 = T(l(0.0)); eps = 1 / T0
    rc = np.array([T(l(v)) for v in np.atleast_1d(nu)]) / T0
    return (rc + eps) / (1 + eps), eps

def a_of(lam, mu, Lam, d, c=1.0):
    r, _ = resid(lam + mu, mu, Lam, d); return c * lam / (lam + mu) * (1 - r)

print('== 10.2 table, Lambda 200, c 1 (note | mine)')
for mu, d in [(2, 10), (2, 20), (0.2, 30), (0.2, 60)]:
    grid = np.linspace(mu, 200 + mu, 20001); r, eps = resid(grid, mu, 200, d)
    a = [a_of(x, mu, 200, d)[0] for x in (mu / 10, mu, 10 * mu, 200)]
    plain = [1 - (1 - x / 200) ** d for x in (mu / 10, mu, 10 * mu)]
    print(f'   mu {mu} d {d}: max r {r.max():.3f} min r {r.min():.2e} | a at mu/10, mu, 10mu, Lam: ' + ' '.join(f'{x:.3f}' for x in a)
          + ' | plain: ' + ' '.join(f'{x:.3f}' for x in plain))

print('== beyond Lambda: a at lambda = Lambda (1 + x), Lambda 200, mu 2 (flip if a > 1, growth if a < 0)')
for c in (1.0, 0.8, 0.5):
    for d in (10, 11, 20, 21):
        row = [a_of(200 * (1 + x), 2, 200, d, c)[0] for x in (1e-4, 1e-3, 1e-2, 0.05, 0.1, 0.33)]
        print(f'   c {c} d {d:2d}: ' + ' '.join(f'{x:+8.3f}' for x in row) + '   (x = 1e-4, 1e-3, 0.01, 0.05, 0.1, 0.33)')

print('== 10.3 carried solve (sympy)')
x, z, lam, mu, w, c, K = sp.symbols('x z lambda mu omega c K', real=True)
A = sp.Matrix([[1, -c * lam], [w, 1 - w * (c * lam + lam + mu)]])   # x' = x - c lam z ; z' = z + w (x' - (lam + mu) z)
print('   trace', sp.simplify(A.trace()), '| det', sp.factor(A.det()))
print('   roots at w = 1/(lam+mu):', [sp.simplify(e) for e in A.subs(w, 1 / (lam + mu)).eigenvals()])
s, b = sp.symbols('s beta', positive=True)                            # s = w (lam + mu), beta = lam / (lam + mu)
disc = sp.expand((2 - s * (1 + c * b)) ** 2 - 4 * (1 - s)); print('   discriminant / s =', sp.factor(sp.simplify(disc / s)))
for cv in (1, 0.5, 0.25): print(f'   theta({cv}) = 4c/(1+c)^2 = {4 * cv / (1 + cv) ** 2:.3f}  -> allowed under-estimate {100 * (1 - 4 * cv / (1 + cv) ** 2):.0f} %')

print('== 10.4 closed loops with the step-aware filter (sympy)')
a = sp.symbols('a', real=True)
M1 = sp.Matrix([[1 - a, a], [0, 1 - K]]); print('   fresh: eigenvalues', list(M1.eigenvals()))
# carried, with filter: state (x, z, e), xh = x - e. Step uses z ~ (G+mu)^-1 xh. Order: step, filter predicts and updates, z refined on xh'.
# x' = x - c lam z ; xh_pred = xh - c lam z ; e' = (1-K)(e) (noise dropped) ; xh' = x' - e' ; z' = z + w (xh' - (lam+mu) z)
e = sp.symbols('e', real=True)
xp = x - c * lam * z; ep = (1 - K) * e; xhp = xp - ep; zp = z + w * (xhp - (lam + mu) * z)
J = sp.Matrix([xp, zp, ep]).jacobian([x, z, e]); P = sp.factor(J.charpoly(sp.Symbol('t')).as_expr())
print('   carried + filter charpoly:', P)
print('   quadratic of 10.3:', sp.factor(A.charpoly(sp.Symbol('t')).as_expr()))

print('== 10.2 CG claim: residual polynomial sign after 8 CG steps on 400 modes in [0.5, 183] + mu (random rhs)')
rng = np.random.default_rng(0); lamv = np.sort(np.concatenate([np.geomspace(0.5, 183, 400)])); muv = 1.83; nuv = lamv + muv
bvec = rng.standard_normal(400) * np.sqrt(lamv)                      # gradient weight ~ sqrt(lambda) (e_k ~ 1)
# CG on diag(nu) x = b: residual polynomial = r_k(nu) via the Lanczos/CG recurrence on the diagonal operator
xk = np.zeros(400); r = bvec.copy(); p = r.copy(); rr = r @ r
for k in range(8):
    Ap = nuv * p; al = rr / (p @ Ap); xk += al * p; r -= al * Ap; rn = r @ r; p = r + rn / rr * p; rr = rn
rpoly = r / bvec                                                     # per-mode residual factor
print(f'   negative on {np.mean(rpoly < 0) * 100:.0f} % of modes, min {rpoly.min():.2f}, eigenvalue range of negative modes '
      f'{lamv[rpoly < 0].min():.2f}-{lamv[rpoly < 0].max():.1f}; flips (a > 1 at c 1): {np.mean(lamv / nuv * (1 - rpoly) > 1) * 100:.0f} %')
