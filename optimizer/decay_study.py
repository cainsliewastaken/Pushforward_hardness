"""Where does weight decay stop helping KronQ? (2026-10-15). The kronm_compare grid had the best decay at the TOP of its range on the
turbulence increment and direct (3e-3 per step) and on the field (1e-3); this goes above it. KronQ exactly (--preset current), decay
per step at peak lr following the schedule; 2 seeds; the references are kronm_compare's 3-seed runs at the old best.
  turbulence (increment, direct; 400k pairs, lr 1e-4, rollout): 1e-2, 3e-2, 1e-1      field p=2 w4096 (lr 1e-3): 3e-3, 1e-2, 3e-2, 1e-1
  python decay_study.py jobs ROOT | work ROOT | summary ROOT REF
"""
import json, math, os, sys, statistics as S
import kronm_compare as K

GRID = {'turb_delta': (1e-4, [1e-2, 3e-2, 1e-1]), 'turb_direct': (1e-4, [1e-2, 3e-2, 1e-1]), 'field': (1e-3, [3e-3, 1e-2, 3e-2, 1e-1])}
REF = {'turb_delta': (1e-4, [3e-4, 1e-3, 3e-3]), 'turb_direct': (1e-4, [3e-4, 1e-3, 3e-3]), 'field': (1e-3, [0.0, 1e-3])}


def jobs(root):
    out = [K.job(t, 'kronq', lr, wd, s, 'run') for t, (lr, wds) in GRID.items() for wd in wds for s in (1, 2)]
    os.makedirs(f'{root}/run/res', exist_ok=True)
    with open(f'{root}/run/jobs.txt', 'w') as fh:
        for t, c in out: fh.write(f'{t}\t{c}\n')
    print(f'{len(out)} jobs -> {root}/run/jobs.txt')


def runs(root, stage, task, lr, wd, seeds):
    out = []
    for s in seeds:
        t = K.job(task, 'kronq', lr, wd, s, stage)[0]; f = f'{root}/{stage}/res/{t}.jsonl'
        if not os.path.exists(f): continue
        r = [json.loads(l) for l in open(f)]; vf = [x['value'] for x in r if x['metric'] == 'val_final']
        ro = {x['step']: x['value'] for x in r if x['metric'] == 'roll_nmse'}
        out.append((vf[-1] if vf else math.nan, S.mean(ro[h] for h in range(1, 21)) if 20 in ro else math.nan))
    return out


def summary(root, ref):
    fmt = lambda xs: (f'{S.mean(xs):.4g} +- {S.stdev(xs):.1g}' if len(xs) > 1 else (f'{xs[0]:.4g}' if xs else '-'))
    stage_of = {1: 'grid', 2: 'seeds', 3: 'seeds'}                      # kronm_compare: seed 1 in grid, 2-3 in seeds (best setting only)
    for task in GRID:
        lr = GRID[task][0]; print(f'== {task} lr {lr:g}   decay per step: val_final' + (' | rollout nMSE mean h1-20' if task.startswith('turb') else ''))
        rows = [(wd, sum((runs(ref, stage_of[s], task, lr, wd, [s]) for s in (1, 2, 3)), []), 'ref') for wd in REF[task][1]]
        rows += [(wd, runs(root, 'run', task, lr, wd, (1, 2)), 'new') for wd in GRID[task][1]]
        for wd, rs, src in rows:
            v = [r[0] for r in rs if math.isfinite(r[0])]; ro = [r[1] for r in rs if math.isfinite(r[1])]
            print(f'  {wd:<8g} ({src}) n={len(rs)}  {fmt(v)}' + (f'  |  {fmt(ro)}' if task.startswith('turb') else '') + ('' if len(v) == len(rs) else f'  ({len(rs) - len(v)} diverged)'))


if __name__ == '__main__':
    cmd, root = sys.argv[1], sys.argv[2]
    if cmd == 'jobs': jobs(root)
    elif cmd == 'work': K.work(root, 'run')
    else: summary(root, sys.argv[3])
