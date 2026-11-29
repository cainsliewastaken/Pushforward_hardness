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


def norms(c):
    """per-order 2-norms of a (K, ...) coefficient array, float64"""
    return c.reshape(c.shape[0], -1).to(F64).pow(2).sum(1).sqrt()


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
