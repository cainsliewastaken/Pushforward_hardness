"""ANALYSIS (fork, 2026-10-19; KALMAN_PLAN.md 4): how many numbers per matrix do the per-mode Kalman gains of v4 + transport need?
Reads --dump_kv files (swin_kalman.py) and, per 2-D tensor, takes the m x n matrix L = log Kv over (left mode, right mode) in SOAP's
basis. Reported per tensor and pooled (energy = sum of squares of L - mean(L), the part a per-tensor gain cannot carry):
  rank r = 1, 2, 4, 8, 16: share of that energy captured by the best rank-r approximation (SVD), memory r (m + n);
  the factored form of --pm5 (row + column effects, additive in log K): share captured by a_i + b_j;
  a smooth function of the two eigenvalues: share captured by a quadratic in (log eig_L, log eig_R) (continuous in curvature, 6 numbers).
  python kv_lowrank.py kv_STEP.pt [...]"""
import sys, torch, numpy as np
RS = [1, 2, 4, 8, 16]
for f in sys.argv[1:]:
    d = torch.load(f, weights_only=False); st = d['state']; tot = 0.0; cap = {r: 0.0 for r in RS}; add = 0.0; smo = 0.0; mem = {r: 0 for r in RS}; full = 0
    print(f'== {f} (step {d["step"]}): {len(st)} tensors with per-mode gains')
    for n_, s in st.items():
        K = s['Kv'].double()
        if K.dim() != 2 or min(K.shape) < 2: continue
        L = K.log(); C = L - L.mean(); e = float((C ** 2).sum()); tot += e; m, n = C.shape; full += m * n
        sv = torch.linalg.svdvals(C) ** 2
        for r in RS: cap[r] += float(sv[:r].sum()); mem[r] += r * (m + n)
        A = C.mean(1, keepdim=True) + C.mean(0, keepdim=True); add += e - float(((C - A) ** 2).sum())
        ev = s['eig']
        if ev is not None and len(ev) == 2 and ev[0] is not None and ev[1] is not None and len(ev[0]) == m and len(ev[1]) == n:
            x = ev[0].double().clamp_min(1e-30).log(); y = ev[1].double().clamp_min(1e-30).log()
            X, Y = torch.meshgrid(x, y, indexing='ij'); B = torch.stack([torch.ones_like(X), X, Y, X * X, Y * Y, X * Y], -1).reshape(-1, 6)
            coef = torch.linalg.lstsq(B, C.reshape(-1, 1)).solution; smo += e - float(((C.reshape(-1, 1) - B @ coef) ** 2).sum())
    print(f'   per-mode log-gain energy beyond a per-tensor gain: {tot:.4g} over {full} entries')
    print('   rank r: ' + ', '.join(f'{r}: {cap[r] / tot:.3f} ({mem[r] / full:.3f} of the memory)' for r in RS))
    print(f'   row + column (--pm5 form): {add / tot:.3f};  quadratic in (log eig_L, log eig_R): {smo / tot:.3f}')
