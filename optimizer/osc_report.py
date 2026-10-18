"""Tables from osc_probe.py outputs (no retraining).  python osc_report.py name=path/osc.pt [...] [--json out.json]

Linear prediction per mode (EMA momentum beta, stiffness a, r = a / a_edge, a_edge = 2 (1 + beta) / (1 - beta)), noise-driven, stationary:
  gradient (or position) lag-1 correlation  rho_g = phi1 / (1 - phi2) = 1 - 2 r       (phi1 = 1 + b - (1 - b) a, phi2 = -b)
  weight-change lag-1 correlation           rho_d = (2 g1 - g0 - g2) / (2 (g0 - g1)),  g0 = 1, g1 = rho_g, g2 = phi1 g1 + phi2
  ringing angle (complex roots)             theta = arccos(phi1 / (2 sqrt b)); period 2 pi / theta steps
A mode oscillates step to step (consecutive gradients of opposite sign on average) when rho_g < 0, i.e. r > 1/2; at r = 1 it flips every
step without decay (the stability edge)."""
import sys, json, math
import numpy as np, torch

EDGES = [0, 1e-3, 3e-3, 0.01, 0.03, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, np.inf]


def pred(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    p1 = 1 + b - (1 - b) * a; p2 = -b; r1 = p1 / (1 - p2); g2 = p1 * r1 + p2
    rd = (2 * r1 - 1 - g2) / (2 * (1 - r1) + 1e-30)
    disc = p1 ** 2 + 4 * p2
    th = np.where(disc < 0, np.arccos(np.clip(p1 / (2 * np.sqrt(b)), -1, 1)), np.where(p1 < 0, np.pi, 0.0))
    return r1, rd, th


def lag1(x):
    x = np.asarray(x, float); t = np.arange(len(x)); x = x - np.polyval(np.polyfit(t, x, 1), t)
    return float((x[1:] * x[:-1]).mean() / (x * x).mean())


def ar2(y):
    y = np.asarray(y, float); t = np.arange(len(y))
    X = np.stack([y[1:-1], y[:-2], np.ones(len(y) - 2), t[2:]], 1); c = np.linalg.lstsq(X, y[2:], rcond=None)[0]
    p1, p2 = c[0], c[1]; disc = p1 ** 2 + 4 * p2
    th = math.acos(max(-1, min(1, p1 / (2 * math.sqrt(-p2))))) if disc < 0 and p2 < 0 else (math.pi if p1 < 0 else 0.0)
    return float(p1), float(p2), th


def report(name, path):
    O = torch.load(path, weights_only=False); C = O['C']; cf = float(np.median(C['clip'])); A = O['A']; B = O['B']
    T = len(C['step']); out = dict(name=name, steps=T, clip_median=cf, step0=O['step0'], lr=O['lr'])
    print(f'\n## {name}  (from step {O["step0"]}, {T} steps, lr {O["lr"]:g}, median clip factor {cf:.3f})')
    print(f'probe loss {C["loss_probe"][0]:.5f} -> {C["loss_probe"][-1]:.5f}; consecutive cosine of the preconditioned probe gradient: median {np.nanmedian(C["cos_prev"]):+.3f}')
    # ---- A: top eigen-directions of the step operator
    a = np.array(A['a_top']) * cf; b = np.array(A['beta_mean']); r = a / (2 * (1 + b) / (1 - b)); pr, pd, pth = pred(a, b)
    G = A['G'].numpy(); Y = A['Y'].numpy(); n = G.shape[1]
    mg = np.array([lag1(G[:, j]) for j in range(n)]); md = np.array([lag1(np.diff(Y[:, j])) for j in range(n)])
    fits = [ar2(Y[:, j]) for j in range(n)]
    print(f'A. top {n} eigen-directions of the step operator (Ritz residual median {np.median(A["ritz_res"]):.3f}; start/end subspace cosines median '
          f'{np.median(A["subspace_cos"]):.3f}, min {np.min(A["subspace_cos"]):.3f}; top a start {a[0]:.0f}, end {A["a_top_end"][0]:.0f})')
    print('| j | a | beta | r = a/a_edge | gradient lag-1 predicted | measured | weight-change lag-1 predicted | measured | AR(2) phi1 pred / fit | phi2 pred / fit | period pred / fit (steps) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for j in list(range(min(10, n))) + [n // 4, n // 2, n - 1]:
        p1p = 1 + b[j] - (1 - b[j]) * a[j]; per_p = 2 * math.pi / pth[j] if pth[j] > 0 else float('inf'); per_f = 2 * math.pi / fits[j][2] if fits[j][2] > 0 else float('inf')
        print(f'| {j + 1} | {a[j]:.1f} | {b[j]:.4f} | {r[j]:.3f} | {pr[j]:+.2f} | {mg[j]:+.2f} | {pd[j]:+.2f} | {md[j]:+.2f} | {p1p:+.3f} / {fits[j][0]:+.3f} | {-b[j]:+.3f} / {fits[j][1]:+.3f} | {per_p:.1f} / {per_f:.1f} |')
    out['A'] = dict(a=a.tolist(), beta=b.tolist(), r=r.tolist(), rho_g_pred=pr.tolist(), rho_g=mg.tolist(), rho_d_pred=pd.tolist(), rho_d=md.tolist(),
                    ar2=fits, subspace_cos=A['subspace_cos'], ritz_res=A['ritz_res'], a_end=[x for x in A['a_top_end']])
    print(f'top {n}: share with measured gradient lag-1 < 0: {np.mean(mg < 0):.2f} (predicted {np.mean(pr < 0):.2f}); corr(pred, measured) {np.corrcoef(pr, mg)[0, 1]:+.2f}; '
          f'median |measured - predicted| {np.median(np.abs(mg - pr)):.2f}')
    # ---- B: every mode in SOAP's basis
    rs, gs, ds, es, ns, rows = [], [], [], [], [], []
    for i in O['idx']:
        S = B['sums'][i]; at = 0.5 * (B['a_start'][i] + B['a_end'][i]).double().numpy() * cf
        bt = B['beta_start'][i]; bt = bt.double().numpy() if torch.is_tensor(bt) else np.full(at.shape, bt)
        rr = at / (2 * (1 + bt) / (1 - bt))
        rg = (S['gg'] / (S['g0'] * S['g1']).sqrt().clamp_min(1e-30)).double().numpy(); rd = (S['uu'] / (S['u0'] * S['u1']).sqrt().clamp_min(1e-30)).double().numpy()
        rs.append(rr.ravel()); gs.append(rg.ravel()); ds.append(rd.ravel()); es.append(S['g1'].double().numpy().ravel())
        ns.append(np.full(rr.size, S['n']))
        ab = np.log(B['a_start'][i].double().numpy().ravel() + 1e-30); ae = np.log(B['a_end'][i].double().numpy().ravel() + 1e-30)
        rows.append((O['names'][i], float(np.corrcoef(ab, ae)[0, 1]), float(np.median(rr)), float(rr.max())))
    r_ = np.concatenate(rs); g_ = np.concatenate(gs); d_ = np.concatenate(ds); e_ = np.concatenate(es); npair = int(np.median(np.concatenate(ns)))
    bt_all = np.concatenate([(lambda bt, at: bt.double().numpy().ravel() if torch.is_tensor(bt) else np.full(at.numel(), bt))(B['beta_start'][i], B['a_start'][i]) for i in O['idx']])
    a_all = r_ * 2 * (1 + bt_all) / (1 - bt_all); pg, pdd, _ = pred(a_all, bt_all)
    W = e_ / e_.sum()
    print(f'B. every mode of the {len(O["idx"])} two-sided SOAP tensors ({r_.size} modes), {npair} consecutive pairs each (white-noise band of a lag-1: +/- {2 / math.sqrt(npair):.2f}); '
          f'stiffness stability start vs end (corr of log a per tensor): median {np.median([x[1] for x in rows]):.2f}')
    print('| r = a/a_edge | modes | share of gradient energy | gradient lag-1 predicted (median) | measured (median) | measured (energy-weighted) | share with lag-1 < 0 | weight-change lag-1 predicted | measured (median) |')
    print('|---|---|---|---|---|---|---|---|---|')
    out['B'] = []
    for lo, hi in zip(EDGES[:-1], EDGES[1:]):
        m = (r_ >= lo) & (r_ < hi)
        if not m.any(): continue
        ew = float((g_[m] * e_[m]).sum() / e_[m].sum())
        row = dict(lo=lo, hi=hi, n=int(m.sum()), energy=float(W[m].sum()), pred_g=float(np.median(pg[m])), g=float(np.median(g_[m])), g_ew=ew,
                   neg=float((g_[m] < 0).mean()), pred_d=float(np.median(pdd[m])), d=float(np.median(d_[m])))
        out['B'].append(row)
        print(f'| {lo:g}-{hi:g} | {row["n"]} | {row["energy"]:.3f} | {row["pred_g"]:+.2f} | {row["g"]:+.2f} | {row["g_ew"]:+.2f} | {row["neg"]:.2f} | {row["pred_d"]:+.2f} | {row["d"]:+.2f} |')
    tot = dict(energy_r_gt_half=float(W[r_ > 0.5].sum()), modes_r_gt_half=float((r_ > 0.5).mean()), g_ew_all=float((g_ * e_).sum() / e_.sum()),
               g_median_all=float(np.median(g_)), corr_pred_meas=float(np.corrcoef(pg, g_)[0, 1]), r_max=float(r_.max()))
    out['B_total'] = tot; out['B_tensors'] = rows
    print(f'modes with r > 1/2: {tot["modes_r_gt_half"]:.4f} of the modes, {tot["energy_r_gt_half"]:.3f} of the gradient energy; energy-weighted lag-1 over all modes '
          f'{tot["g_ew_all"]:+.2f}, median {tot["g_median_all"]:+.2f}; corr(predicted, measured) over modes {tot["corr_pred_meas"]:+.2f}; largest r {tot["r_max"]:.2f}')
    return out


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if '=' in x and not x.startswith('--')]; js = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
    res = [report(*x.split('=', 1)) for x in args]
    if js: json.dump(res, open(js, 'w'), indent=1)
