"""Taylor-mode forward pass of the yardstick_seq transformer along a direction u (DESIGN O5).

taylor(p, u, x, k) returns (zs, r_lin): zs = [z_0, ..., z_k], the Taylor coefficients in eta of the read-out values
z(eta) = fwd(p + eta u, x) (z_0 = fwd(p, x)); r_lin = the linearised source rate max_s r_s(u) (DESIGN O5: tanh poles exact for
one hidden layer, linearised otherwise; LayerNorm variance zeros of the linearised input; softmax denominators bounded by the
spread of the first score coefficient: no zero of sum_s w_s exp(eta a_s), w_s > 0, while |eta| (max a - min a) / 2 < pi / 2).
The radius along u is then at least about 1 / r_lin [truncation: source inputs linearised in eta].
Series are lists of tensors; products are Cauchy products cut at order k [truncation: order k, a parameter].
"""
import math

import torch

import yardstick_seq as ys


def cmul(a, b):
    k = len(a) - 1
    return [sum(a[i] * b[j - i] for i in range(j + 1)) for j in range(k + 1)]


def cmm(a, b):
    """Cauchy product with matrix multiplication a @ b."""
    k = len(a) - 1
    return [sum(a[i] @ b[j - i] for i in range(j + 1)) for j in range(k + 1)]


def lin(xs, W0, W1, b0=None, b1=None):
    out = [xs[j] @ W0.T + (xs[j - 1] @ W1.T if j >= 1 else 0) for j in range(len(xs))]
    if b0 is not None:
        out[0] = out[0] + b0
        if len(out) > 1:
            out[1] = out[1] + b1
    return out


def spow(x, al):
    """(sum x_j t^j)^al, x_0 > 0 elementwise."""
    k = len(x) - 1
    y = [x[0] ** al]
    for n in range(1, k + 1):
        y.append(sum((al * m - (n - m)) * x[m] * y[n - m] for m in range(1, n + 1)) / (n * x[0]))
    return y


def sexp(x):
    k = len(x) - 1
    y = [torch.exp(x[0])]
    for n in range(1, k + 1):
        y.append(sum(m * x[m] * y[n - m] for m in range(1, n + 1)) / n)
    return y


def stanh(z):
    k = len(z) - 1
    t = [torch.tanh(z[0])]
    s = [1 - t[0] ** 2]                 # s = 1 - t^2
    for n in range(1, k + 1):
        t.append(sum(m * z[m] * s[n - m] for m in range(1, n + 1)) / n)
        s.append(-sum(t[i] * t[n - i] for i in range(n + 1)))
    return t


def sln(h, rates):
    mu = [hj.mean(-1, keepdim=True) for hj in h]
    c = [hj - m for hj, m in zip(h, mu)]
    var = [v.mean(-1, keepdim=True) for v in cmul(c, c)]
    var[0] = var[0] + 1e-6
    if len(c) > 1:                      # linearised source: var(c0 + eta c1) = A eta^2 + B eta + C, nearest complex root
        A = (c[1] ** 2).mean(-1)
        C = (c[0] ** 2).mean(-1) + 1e-6
        tau = torch.sqrt(C / A.clamp_min(1e-300))   # discriminant < 0 (Cauchy-Schwarz, eps > 0): |root| = sqrt(C/A)
        rates.append(float((1 / tau.clamp_min(1e-30)).max()))
    r = spow(var, -0.5)
    return cmul(c, r)


def ssoftmax(S, rates):
    k = len(S) - 1
    m0 = S[0].max(-1, keepdim=True).values
    S0 = S[0] - m0
    masked = torch.isinf(S0)
    Ss = [S0] + [torch.where(masked, torch.zeros_like(Sj), Sj) for Sj in S[1:]]
    if k >= 1:
        a = Ss[1].masked_fill(masked, float("nan"))
        spread = torch.nan_to_num(a, nan=-1e30).max(-1).values - torch.nan_to_num(a, nan=1e30).min(-1).values
        rates.append(float((spread / math.pi).max()))
    e = sexp(Ss)
    e = [torch.where(masked, torch.zeros_like(ej), ej) for ej in e]
    s = [ej.sum(-1, keepdim=True) for ej in e]
    return cmul(e, spow(s, -1.0))


def taylor(p, u, x, k):
    D = ys.D
    rates = []
    h = [p["emb"][x] + p["pos"], u["emb"][x] + u["pos"]] + [torch.zeros_like(p["pos"].expand(x.shape + (D,)))] * (k - 1)
    h = h[:k + 1]
    for b in range(ys.NB):
        W = lambda n: (p["b%d.%s" % (b, n)], u["b%d.%s" % (b, n)])
        a = sln(h, rates)
        q, kk, v = lin(a, *W("q")), lin(a, *W("k")), lin(a, *W("v"))
        S = [s / math.sqrt(D) for s in cmm(q, [t.transpose(-1, -2) for t in kk])]
        S[0] = S[0] + ys.MASK
        att = ssoftmax(S, rates)
        mix = lin(cmm(att, v), *W("o"))
        h = [hj + mj for hj, mj in zip(h, mix)]
        m = sln(h, rates)
        z = lin(m, *W("w1"), *W("c1"))
        if k >= 1:                       # tanh poles of the linearised pre-activation: rate |z_1| / sqrt(z_0^2 + pi^2/4)
            rates.append(float((z[1].abs() / torch.sqrt(z[0] ** 2 + math.pi ** 2 / 4)).max()))
        t = stanh(z)
        out = lin(t, *W("w2"), *W("c2"))
        h = [hj + oj for hj, oj in zip(h, out)]
    f = sln(h, rates)
    zs = lin(f, p["head"], u["head"], p["hb"], u["hb"])
    return zs, max(rates) if rates else 0.0
