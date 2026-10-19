"""ANALYSIS (fork, 2026-10-18): the projection test of the facts note (F14, Open). Is the momentum runs' short-period oscillation the
underdamped ringing of their top directions? Reads osc_probe.OscProbe outputs (swin_kalman.py --osc_dir; no retraining).

Per top direction j of the step operator M = lr cf (2/N) P^1/2 J^T J P^1/2 at the start (OscProbe part A: a_j, effective momentum
beta_j, probe-gradient coordinate G_j(t) on a fixed probe batch, position coordinate Y_j(t)):
  measured: autocorrelation of the linearly detrended G_j at lags 1..10, and the period of the largest periodogram peak (f > 0);
  predicted (linear, noise-driven, stationary AR(2) with phi1 = 1 + b - (1 - b) a, phi2 = -b): rho_1 = phi1 / (1 - phi2),
  rho_k = phi1 rho_k-1 + phi2 rho_k-2; ringing period 2 pi / arccos(phi1 / (2 sqrt b)).
  python osc_proj.py name=path/osc.pt [...] [--json out.json] [--top 16] [--drop 50]"""
import sys, json, math
import numpy as np, torch

LAGS = list(range(1, 11))


def acf(x, lags):
    x = np.asarray(x, float); t = np.arange(len(x)); x = x - np.polyval(np.polyfit(t, x, 1), t); d = (x * x).mean()
    return [float((x[k:] * x[:-k]).mean() / d) for k in lags]


def peak_period(x):
    x = np.asarray(x, float); t = np.arange(len(x)); x = x - np.polyval(np.polyfit(t, x, 1), t)
    P = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x))
    k = 1 + int(np.argmax(P[1:])); return float(1 / f[k]), float(P[k] / P[1:].sum())


def pred(a, b, lags):
    p1 = 1 + b - (1 - b) * a; p2 = -b; r = [1.0, p1 / (1 - p2)]
    for _ in range(2, max(lags) + 1): r.append(p1 * r[-1] + p2 * r[-2])
    c = p1 / (2 * math.sqrt(b)) if b > 0 else 2.0
    per = 2 * math.pi / math.acos(c) if -1 < c < 1 else (2.0 if p1 < 0 else float('inf'))
    return [r[k] for k in lags], per, a / (2 * (1 + b) / (1 - b))


def main():
    args = [x for x in sys.argv[1:]]; out = None; top = 16; drop = 50
    if '--json' in args: i = args.index('--json'); out = args[i + 1]; del args[i:i + 2]
    if '--top' in args: i = args.index('--top'); top = int(args[i + 1]); del args[i:i + 2]
    if '--drop' in args: i = args.index('--drop'); drop = int(args[i + 1]); del args[i:i + 2]
    R = {}
    for spec in args:
        name, path = spec.split('=', 1); d = torch.load(path, weights_only=False, map_location='cpu'); A = d['A']
        G = A['G'].double().numpy()[drop:]; Y = A['Y'].double().numpy()[drop:]; n = min(top, G.shape[1])
        print(f'== {name}: {G.shape[0]} steps after dropping {drop}; top {n} of {G.shape[1]} directions; lr {d["lr"]:g}')
        print('   j      a    beta  a/edge  pred.period | meas. peak period (share) | lag 1..5 measured            | lag 1..5 predicted')
        rows = []
        for j in range(n):
            a, b = float(A['a_top'][j]), float(A['beta_mean'][j]); pa, pper, r = pred(a, b, LAGS)
            ma = acf(G[:, j], LAGS); per, sh = peak_period(G[:, j]); my = acf(Y[:, j], LAGS[:2])
            rows.append(dict(j=j, a=a, beta=b, beta_spread=float(A['beta_spread'][j]), a_over_edge=r, pred_period=pper, pred_acf=pa,
                             meas_acf=ma, meas_period=per, peak_share=sh, Y_acf12=my, a_end=float(A['a_top_end'][j]) if A.get('a_top_end') else None,
                             subspace_cos=float(A['subspace_cos'][j]) if A.get('subspace_cos') else None))
            print(f'   {j:2d} {a:7.1f} {b:7.4f}  {r:5.2f}  {pper:6.2f}      | {per:6.2f} ({sh:.2f})            | '
                  + ' '.join(f'{x:+.2f}' for x in ma[:5]) + '  | ' + ' '.join(f'{x:+.2f}' for x in pa[:5]))
        R[name] = rows
    if out: json.dump(R, open(out, 'w')); print('wrote', out)


if __name__ == '__main__':
    main()
