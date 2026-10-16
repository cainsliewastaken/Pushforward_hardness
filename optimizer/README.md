# optimizer/

## THE MAIN OPTIMIZER: `kronq_main.py` (class `KronQ`)

This is the method. It is self-contained (it does not import the research code) and contains only what was kept:
the per-layer Kronecker eigenbasis (blocks of 256), the sign of the momentum times a learned per-mode weight (one-step hypergradient),
weights in ordinary coordinates with the gradient rotated in and the update rotated out, the basis work in fp32, the QR guard, and
decoupled decay per step (fresh and finite data both gain from it; see below). What was dropped, and why, is listed in its docstring and in
`paper/notes/OPTIMIZER_PLAN.md` (section 2b and the results tables).

Run it through the harness with the preset (the preset sets every option; explicit options override; dropped options are refused):

    python scale_study.py --preset current --lr 1e-3 --wd_abs 3e-3 ...     # fresh data (the field problem)
    python scale_study.py --preset current --lr 1e-4 --wd_abs 1e-2 ...     # finite / replayed data (turbulence)

Decay per step at peak lr (it follows the lr schedule), raised 2026-10-15 from 1e-3 (decay_study.py, explore_test; KronQ, 2-3 seeds):
- turbulence increment, 400k pairs: val 0.113 at 3e-3 -> 0.0936 at 1e-2 (rollout steps 1-20: 0.210 -> 0.199); 3e-2 worse, 1e-1 much worse.
  Turbulence direct: 0.0441 -> 0.0414 at 1e-2 (3e-2 about equal). 64x64 at 100k pairs: 0.2763 at 3e-3 -> 0.2427 at 1e-2.
- field p = 2, width 4096: val 0.0455 at 1e-3 -> 0.025-0.028 at 3e-3, with a wide seed spread (+-0.009); 1e-2 is erratic (0.092 +- 0.04).
  The field's best decay sits next to an instability; 3e-3 is provisional until more seeds are in.
- CIFAR-100 (bench/cifar.py): 1e-3 per step (77.6 %), 3e-3 about equal (77.4 %).
The class default stays 0: the right value depends on the task, so it is given explicitly.

`--preset current` selects `--opt kronq_main`. Equivalence: on CPU it reproduced the research configuration
`--opt kronqf --orig 1 --orig_hp rot,stats,refresh --qr_guard 1 --cap 0 --rem 0` to every printed digit (200 steps, with and without decay),
as extracted (commit 9bd2d1a).

Since 2026-10-14 it no longer stores the previous push the hypergradient needs (2 bytes per parameter, in bf16). It is rebuilt
from the momentum and the log-weight before they are updated, so the method is unchanged. The hypergradient now uses exp(u)
unrounded instead of the bf16 copy, so the match to that commit is to rounding:
- identical for the first two steps;
- after 200 steps (CPU, 3 seeds, with and without decay) the losses are within 0.1-3.5 %, against 0-3 % for the same optimizer
  with its inputs nudged by 1e-7.

The optimizer state is now momentum + log-weight (bf16 each) plus the block factors.

## Research code (kept to reproduce the record; do not use for new runs)

- `kronq_fast.py` (`--opt kronqf`): the research harness with every component tried (budget, cap, slow adaptation, cross-fitting,
  shrinks, gating, diagnostics), weights in the rotating basis.
- `kronq_orig.py` (`--opt kronqf --orig 1`): the refactor as developed, with its precision switches.
- `slow_adapt.py`, `mechanism.py`, `tracking.py`, `preflight.py`: diagnostics and dropped controllers.
- `scale_*.sh`: one launcher per experiment, named in `paper/notes/REPORT.md`; their outputs live under `$SCRATCH/l63_held_rough/runs/`.
