"""Why did a probe on part of the batch train better? (2026-10-15; kronqx_compare set b: probe on 64 of 256 rows beat the full probe on
the rough field and both turbulence targets, 3 seeds). All runs KronQ exactly (kronqx mode probe) except the named change; rough field
p=2 width 4096 (lr 1e-3, decay 1e-3) and turbulence increment width 4096 (lr 1e-4, decay 3e-3, rollout), seeds 1-3, same allocation.
  r16 ... r256   probe on the first k rows (r256 = KronQ): is the gain real, and monotone in k?
  r64_sbeta      64 rows with the S EMA at 0.9875 (as many samples as 256 rows at 0.95): does it come from the noise level?
  r256_tailrot   all rows, random rotation of each S block's tail at every refresh: does a noisy tail basis reproduce it?
  r256_usmooth   all rows, u shrunk halfway to its S-block mean at every refresh: does averaging the multipliers reproduce it?
  python probe_study.py jobs ROOT | work ROOT | summary ROOT
"""
import json, math, os, sys, statistics as S
import kronm_compare as K

TASKS = {'turb_delta': '--problem turb --turb_cache $SCRATCH/l63_held_rough/data/turb64_lead10_400k.npz --turb_cpu 1 --turb_onepass 1 --turb_target delta '
                       '--width 4096 --depth 2 --eval_every 250 --nval 4096 --batch 256 --steps 31240 --rollout 100 --rollout_starts 64 --lr 1e-4 --wd_abs 3e-3',
         'field': '--problem field --p 2 --width 4096 --depth 2 --batch 256 --steps 5000 --eval_every 250 --nval 4096 --lr 1e-3 --wd_abs 1e-3'}
OPT = '--preset current --opt kronqx --kx_mode probe --kx_log 1'
VARIANTS = {'r16': '--kx_probe_rows 16', 'r32': '--kx_probe_rows 32', 'r64': '--kx_probe_rows 64', 'r128': '--kx_probe_rows 128', 'r256': '',
            'r64_sbeta': '--kx_probe_rows 64 --kx_s_beta 0.9875', 'r256_tailrot': '--kx_tail_rot 1', 'r256_usmooth': '--kx_u_smooth 0.5'}


def tag(task, v, seed): return f'{task}__{v}__s{seed}'


def jobs(root):
    out = [(tag(t, v, s), f'scale_study.py {OPT} {TASKS[t]} {VARIANTS[v]} --seed {s} --out $ROOT/run/res/{tag(t, v, s)}.jsonl')
           for t in TASKS for s in (1, 2, 3) for v in VARIANTS]
    os.makedirs(f'{root}/run/res', exist_ok=True)
    with open(f'{root}/run/jobs.txt', 'w') as fh:
        for t, c in out: fh.write(f'{t}\t{c}\n')
    print(f'{len(out)} jobs -> {root}/run/jobs.txt')


def summary(root):
    for task in TASKS:
        print(f'== {task}   val_final mean +- sd over seeds' + ('; rollout nMSE mean h1-20' if task.startswith('turb') else ''))
        for v in VARIANTS:
            vals, ros = [], []
            for s in (1, 2, 3):
                f = f'{root}/run/res/{tag(task, v, s)}.jsonl'
                if not os.path.exists(f): continue
                r = [json.loads(l) for l in open(f)]; vf = [x['value'] for x in r if x['metric'] == 'val_final']
                if vf and math.isfinite(vf[-1]): vals.append(vf[-1])
                ro = {x['step']: x['value'] for x in r if x['metric'] == 'roll_nmse'}
                if ro: ros.append(S.mean(ro[h] for h in range(1, 21)))
            fmt = lambda xs: (f'{S.mean(xs):.4g} +- {S.stdev(xs):.2g}' if len(xs) > 1 else (f'{xs[0]:.4g}' if xs else '-'))
            print(f'  {v:14s} n={len(vals)}  {fmt(vals)}' + (f'   rollout {fmt(ros)}' if ros else ''))


if __name__ == '__main__':
    cmd, root = sys.argv[1], sys.argv[2]
    if cmd == 'jobs': jobs(root)
    elif cmd == 'work': K.work(root, 'run')
    else: summary(root)
