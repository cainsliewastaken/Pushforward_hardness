"""ANALYSIS (STABLE_PER_MODE_OPTIMIZER.md 17.7 M1): reads --resp_dir/resp_s{seed}.pt (osc_probe.RespProbe) and reports, by deciles of
SOAP's diagonal stiffness a = lr lambda / sqrt(v):
  1. the measured same-batch response a_k(t) = 1 - G1/G0: median, interquartile range, share > 1 (flip) and > 2 (growth);
  2. is a_k a property of the mode? share of a_k's variance explained by the mode's own time mean (between-mode / total), and the
     lag-1 autocorrelation of a_k(t) within a mode;
  3. does the mode's own weight change explain its gradient change? per mode, least squares (G1 - G0)(t) = h_k D(t) over t: h_k (the
     self-curvature the step experiences; positive = curvature) and R^2. Low R^2 = the coordinate's response is set by other modes (coupling), not by itself;
  4. prediction of flips: a filtered estimate a_hat_k(t) (EMA of past same-batch a_k weighted by G0^2, half-life H steps) against the next
     step's a_k(t+1) > 1: correlation and AUC; the same with the free estimator 1 - G0(t+1)/G0(t) (consecutive batches);
  5. noise against signal: spread of a_k by quantiles of |G0|.
Writes resp_report_s{seed}.json next to the input.  python resp_report.py DIR SEED [DROP] [H]"""
import sys, json, math
import numpy as np, torch
D_, S_ = sys.argv[1], int(sys.argv[2]); DROP = int(sys.argv[3]) if len(sys.argv) > 3 else 20; H = float(sys.argv[4]) if len(sys.argv) > 4 else 10
d = torch.load(f'{D_}/resp_s{S_}.pt', weights_only=False)
G0, G1, Dw = (d[k][DROP:].double().numpy() for k in ('G0', 'G1', 'D')); dec = d['decile'].numpy(); A = d['a'].numpy()
T, M = G0.shape; ok = np.abs(G0) > 1e-30
a = np.where(ok, 1 - G1 / np.where(ok, G0, 1), np.nan)
out = dict(seed=S_, steps=T, modes=M, drop=DROP, H=H, deciles=[])
def auc(score, lab):
    m = np.isfinite(score) & np.isfinite(lab.astype(float)); s, l = score[m], lab[m]
    if l.sum() == 0 or l.sum() == len(l): return float('nan')
    r = np.argsort(np.argsort(s)) + 1; return float((r[l].sum() - l.sum() * (l.sum() + 1) / 2) / (l.sum() * (len(l) - l.sum())))
# 4. filtered estimate from past same-batch responses, weight G0^2; and the free estimator from consecutive batches
w = G0 ** 2; b = 0.5 ** (1 / H); num = np.zeros(M); den = np.zeros(M); ahat = np.full((T, M), np.nan)
for t in range(T):
    ahat[t] = np.where(den > 0, num / np.maximum(den, 1e-300), np.nan)          # estimate BEFORE seeing step t
    at = np.nan_to_num(a[t]); num = b * num + w[t] * at; den = b * den + w[t]
free = np.full((T, M), np.nan); free[1:] = np.where(np.abs(G0[:-1]) > 1e-30, 1 - G0[1:] / np.where(np.abs(G0[:-1]) > 1e-30, G0[:-1], 1), np.nan)
print(f'== seed {S_}: {M} modes, {T} steps after dropping {DROP}; filter half-life {H} steps')
print('decile | a diag (lr lam/sqrt v) | measured a: median [IQR], share >1, >2 | var share of mode mean, lag-1 ACF of a | self-curvature h, median R^2 | '
      'flip next step: AUC filtered / free, corr(a_hat, a_next)')
for j in range(10):
    m = dec == j; aj = a[:, m]; fin = np.isfinite(aj)
    med, q1, q3 = np.nanmedian(aj), np.nanpercentile(aj, 25), np.nanpercentile(aj, 75)
    s1, s2 = float(np.nanmean(aj > 1)), float(np.nanmean(aj > 2))
    clip = np.clip(aj, -5, 5); mm = np.nanmean(clip, 0); tot = np.nanvar(clip); between = np.nanvar(mm)
    x = clip - mm; ac = np.nanmean(x[1:] * x[:-1]) / max(np.nanmean(x * x), 1e-300)
    dG = (G1 - G0)[:, m]; dw = Dw[:, m]; h = (dG * dw).sum(0) / np.maximum((dw * dw).sum(0), 1e-300)
    res = dG - h * dw; r2 = 1 - (res ** 2).sum(0) / np.maximum(((dG - dG.mean(0)) ** 2).sum(0), 1e-300)
    lab = (a[1:, m] > 1); sc = ahat[1:, m]; fr = free[:-1, m] if T > 1 else sc
    au_f = auc(sc.ravel(), lab.ravel()); au_free = auc(free[1:, m][:-1].ravel() if T > 2 else sc.ravel(), lab[1:].ravel() if T > 2 else lab.ravel())
    mk = np.isfinite(sc) & np.isfinite(a[1:, m]); cc = float(np.corrcoef(np.clip(sc[mk], -5, 5), np.clip(a[1:, m][mk], -5, 5))[0, 1]) if mk.sum() > 10 else float('nan')
    row = dict(decile=j, a_diag=float(np.median(A[m])), a_med=float(med), a_q1=float(q1), a_q3=float(q3), share_gt1=s1, share_gt2=s2,
               var_share_mode_mean=float(between / max(tot, 1e-300)), acf1=float(ac), h_med=float(np.median(h)), r2_med=float(np.median(r2)),
               r2_q90=float(np.percentile(r2, 90)), auc_filtered=au_f, auc_free=au_free, corr_filtered=cc)
    out['deciles'].append(row)
    print(f'  {j:2d}   | {row["a_diag"]:.2e} | {med:+.2f} [{q1:+.2f}, {q3:+.2f}], {s1:.2f}, {s2:.2f} | {row["var_share_mode_mean"]:.3f}, {ac:+.3f} | '
          f'h {row["h_med"]:.3g}, R^2 {row["r2_med"]:.3f} (90 % {row["r2_q90"]:.3f}) | {au_f:.3f} / {au_free:.3f}, {cc:+.3f}')
# 5. spread of a by |G0|
qs = np.nanpercentile(np.abs(G0[ok]), [0, 20, 40, 60, 80, 100]); out['by_g'] = []
print('|G0| quintile | median a, IQR, share > 1')
for lo, hi in zip(qs[:-1], qs[1:]):
    m = ok & (np.abs(G0) >= lo) & (np.abs(G0) <= hi); x = a[m]
    r = dict(lo=float(lo), hi=float(hi), med=float(np.nanmedian(x)), q1=float(np.nanpercentile(x, 25)), q3=float(np.nanpercentile(x, 75)), gt1=float(np.nanmean(x > 1)))
    out['by_g'].append(r); print(f'  [{lo:.2e}, {hi:.2e}] | {r["med"]:+.2f} [{r["q1"]:+.2f}, {r["q3"]:+.2f}], {r["gt1"]:.2f}')
L0, L1 = np.array(d['loss_before']), np.array(d['loss_after'])
out['batch_loss_ratio_median'] = float(np.median(L1 / L0)); print(f'same-batch loss after / before the step, median {out["batch_loss_ratio_median"]:.3f}; clip factor median {np.median(d["cf"]):.3f}')
json.dump(out, open(f'{D_}/resp_report_s{S_}.json', 'w'), indent=1)
