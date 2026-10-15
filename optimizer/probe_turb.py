"""Probe-rows effect on turbulence across coarseness (2026-10-15). probe_study found the S-factor probe on 64-128 of 256 rows 11-25 %
better than the full probe on the rough field (3 seeds) and 5-7 % on the 64x64 turbulence increment (within about one seed spread);
multiplier smoothing hurt and random tail rotation did nothing. Here: the turbulence increment at three spatial resolutions with the
data size held fixed within each group, and the noise-vs-freshness split of the S statistics.
  settings: 100k pairs: 64x64, 128x128 (7810 steps = 20 passes); 8k pairs (first 8k of each set): 64, 128, 256 (3125 steps = 100 passes)
  variants: rows 16 / 32 / 64 / 128 / 256 at the S window beta 0.95 (about 20 steps); r256_b80 (256 rows, beta 0.8: the sample count of
            64 rows, fresher); r64_b9875 (64 rows, beta 0.9875: the sample count of 256 rows, staler); 3 seeds
  field p=2 w4096: r256_b80 and r16_b9875 (the same split where the effect is clearest)
Stage lr: lr in {5e-5, 1e-4, 2e-4} at 256 rows, seed 1, per setting. Stage main: the best lr.
  python probe_turb.py jobs ROOT lr|main     work ROOT STAGE     summary ROOT
"""
import json, math, os, sys, statistics as S
import kronm_compare as K

D = '$SCRATCH/l63_held_rough/data'
SETTINGS = {'r64_n100k': f'--turb_cache {D}/turb64_lead10_100k.npz --turb_cpu 1 --steps 7810 --nval 2048',
            'r128_n100k': f'--turb_cache {D}/turb128_lead10_100k.npz --turb_cpu 1 --steps 7810 --nval 2048',
            'r64_n8k': f'--turb_cache {D}/turb64_lead10_100k.npz --turb_ntrain 8000 --steps 3125 --nval 1024',
            'r128_n8k': f'--turb_cache {D}/turb128_lead10_100k.npz --turb_ntrain 8000 --steps 3125 --nval 1024',
            'r256_n8k': f'--turb_cache {D}/turb256_lead10_8k.npz --turb_ntrain 8000 --steps 3125 --nval 1024'}
TURB = '--problem turb --turb_target delta --turb_onepass 1 --width 4096 --depth 2 --batch 256 --eval_every 250 --rollout 50 --rollout_starts 32 --wd_abs 3e-3'
FIELD = '--problem field --p 2 --width 4096 --depth 2 --batch 256 --steps 5000 --eval_every 250 --nval 4096 --lr 1e-3 --wd_abs 1e-3'
OPT = '--preset current --opt kronqx --kx_mode probe --kx_log 1'
VARIANTS = {'r16': '--kx_probe_rows 16', 'r32': '--kx_probe_rows 32', 'r64': '--kx_probe_rows 64', 'r128': '--kx_probe_rows 128', 'r256': '',
            'r256_b80': '--kx_s_beta 0.8', 'r64_b9875': '--kx_probe_rows 64 --kx_s_beta 0.9875'}
FVARIANTS = {'r256_b80': '--kx_s_beta 0.8', 'r16_b9875': '--kx_probe_rows 16 --kx_s_beta 0.9875'}
LRS = [5e-5, 1e-4, 2e-4]


def tag(task, v, lr, seed): return f'{task}__{v}__lr{lr:g}__s{seed}'


def val(root, stage, t):
    f = f'{root}/{stage}/res/{t}.jsonl'
    if not os.path.exists(f): return None
    r = [json.loads(l) for l in open(f)]; vf = [x['value'] for x in r if x['metric'] == 'val_final']
    ro = {x['step']: x['value'] for x in r if x['metric'] == 'roll_nmse'}
    return (vf[-1] if vf else math.nan, S.mean(ro[h] for h in range(1, 21)) if all(h in ro for h in range(1, 21)) else math.nan)


def best_lr(root, st):
    sc = [((val(root, 'lr', tag(st, 'r256', lr, 1)) or (math.nan,))[0], lr) for lr in LRS]; sc = [x for x in sc if math.isfinite(x[0])]
    return min(sc)[1] if sc else None


def jobs(root, stage):
    out = []
    if stage == 'lr':
        for st in ('r256_n8k', 'r128_n100k', 'r128_n8k', 'r64_n100k', 'r64_n8k'):              # longest first
            for lr in LRS: t = tag(st, 'r256', lr, 1); out.append((t, f'scale_study.py {OPT} {TURB} {SETTINGS[st]} --lr {lr} --seed 1 --out $ROOT/lr/res/{t}.jsonl'))
    else:
        for st in ('r256_n8k', 'r128_n100k', 'r128_n8k', 'r64_n100k', 'r64_n8k'):
            lr = best_lr(root, st)
            if lr is None: print(f'{st}: no lr result, skipped'); continue
            for s in (1, 2, 3):
                for v, fl in VARIANTS.items(): t = tag(st, v, lr, s); out.append((t, f'scale_study.py {OPT} {TURB} {SETTINGS[st]} {fl} --lr {lr} --seed {s} --out $ROOT/main/res/{t}.jsonl'))
        for s in (1, 2, 3):
            for v, fl in FVARIANTS.items(): t = tag('field', v, 1e-3, s); out.append((t, f'scale_study.py {OPT} {FIELD} {fl} --seed {s} --out $ROOT/main/res/{t}.jsonl'))
    os.makedirs(f'{root}/{stage}/res', exist_ok=True)
    with open(f'{root}/{stage}/jobs.txt', 'w') as fh:
        for t, c in out: fh.write(f'{t}\t{c}\n')
    print(f'{len(out)} jobs -> {root}/{stage}/jobs.txt')


def summary(root):
    fmt = lambda xs: (f'{S.mean(xs):.4g} +- {S.stdev(xs):.1g}' if len(xs) > 1 else (f'{xs[0]:.4g}' if xs else '-'))
    for st in list(SETTINGS) + ['field']:
        lr = 1e-3 if st == 'field' else best_lr(root, st)
        if lr is None: continue
        print(f'== {st} lr {lr:g}   val_final' + ('' if st == 'field' else ' | rollout nMSE mean h1-20'))
        for v in (FVARIANTS if st == 'field' else VARIANTS):
            rs = [val(root, 'main', tag(st, v, lr, s)) for s in (1, 2, 3)]; rs = [r for r in rs if r]
            print(f'  {v:10s} n={len(rs)}  {fmt([r[0] for r in rs if math.isfinite(r[0])])}' + ('' if st == 'field' else f'  |  {fmt([r[1] for r in rs if math.isfinite(r[1])])}'))


if __name__ == '__main__':
    cmd, root = sys.argv[1], sys.argv[2]
    if cmd == 'jobs': jobs(root, sys.argv[3])
    elif cmd == 'work': K.work(root, sys.argv[3])
    else: summary(root)
