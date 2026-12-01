"""rootR.py -- torch port of best_step/verification/tf_check.py `radius` (A1 stage 1a contract v5, "The root test").

radius(c): c has shape (K, ...), the Taylor coefficients of orders 0..K-1 of the outputs along a step.
  n_k = ||c_k||_2 (the only use of c);  envelope env_k = max(n_{k-7..k}) (window width 8) for k in [K//2, K);
  env all < 1e-280 -> inf;  otherwise slope of the least-squares line through (k, log(env_k + 1e-300)), radius = exp(-slope).
[truncation: finite-K estimate of a limsup; K a parameter.]  For "K_rt" the series is taken to order K_rt: K = K_rt + 1 entries.
Computed in float64 whatever the default dtype.  Never imports tf_check.py (numpy; sets float64 as default dtype at import).
"""
import torch

WIN, ENV_ZERO, FLOOR = 8, 1e-280, 1e-300
F64 = torch.float64


def ssq_safe(z):
    """2-norm of z in float64 without overflowing the square: max|z| * sqrt(sum((z / max|z|)^2)) (LAPACK dnrm2's scaling).
    Equals sqrt(sum z^2) to rounding wherever that is finite; finite wherever every entry of z is finite.  (rho_fix variant B,
    a1s1b_red.ssq_safe, verbatim.)"""
    z = z.to(F64)
    a = z.abs().max()
    if not bool(torch.isfinite(a)) or float(a) == 0.0:
        return z.pow(2).sum().sqrt()                   # zero coefficient (exactly 0) or a non-finite entry (propagates)
    return a * (z / a).pow(2).sum().sqrt()


def norms(c):
    """per-order 2-norms of a (K, ...) coefficient array, float64; overflow-safe per order (rho_fix variant B: the square of an
    entry is never formed, so a coefficient norm up to 1.8e308 stays finite).  A caller that squares the result can still overflow."""
    c = c.reshape(c.shape[0], -1)
    return torch.stack([ssq_safe(ck) for ck in c])


def radius_from_norms(nk):
    nk = torch.as_tensor(nk).to(F64).flatten()
    K = nk.numel()
    ks = torch.arange(K // 2, K, dtype=F64, device=nk.device)
    env = torch.stack([nk[max(0, k - (WIN - 1)):k + 1].max() for k in range(K // 2, K)])
    if bool((env < ENV_ZERO).all()):
        return float("inf")
    y = torch.log(env + FLOOR)
    kc = ks - ks.mean()
    slope = (kc * (y - y.mean())).sum() / (kc * kc).sum()
    return float(torch.exp(-slope))


def radius(c):
    return radius_from_norms(norms(c))
