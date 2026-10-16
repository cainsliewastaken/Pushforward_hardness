# optimizer/

## THE MAIN OPTIMIZER: `kronq_main.py` (class `KronQ`)

This is the method. It is self-contained (it does not import the research code) and contains only what was kept:
the per-layer Kronecker eigenbasis (blocks of 256), the sign of the momentum times a learned per-mode weight (one-step hypergradient),
weights in ordinary coordinates with the gradient rotated in and the update rotated out, the basis work in fp32, the QR guard, and
decoupled decay per step (fresh and finite data both gain from it; see below). What was dropped, and why, is listed in its docstring and in
`paper/notes/OPTIMIZER_PLAN.md` (section 2b and the results tables).

Run it through the harness with the preset (the preset sets every option; explicit options override; dropped options are refused):

    python scale_study.py --preset current --lr 1e-3 --wd_abs 5e-3 ...     # fresh data (the rough field, p = 2, width 4096)
    python scale_study.py --preset current --lr 1e-4 --wd_abs 1e-2 ...     # finite / replayed data (turbulence, 400k pairs)

Decay per step at peak lr, tied to the lr schedule (measured 2026-10-15; runs in $SCRATCH: decay_study, rule_r1, rule_r2, calib, decay_online):
- It must stay tied to lr: a constant decay, or one with a floor at 30 % of peak, collapses the fit late (turbulence val 1.05 / 0.84).
- Rough field p = 2, width 4096, lr 1e-3: 1e-3 -> 0.0467, 3e-3 -> 0.0275, 5e-3 -> 0.0171 +- 0.0007 (best), 7e-3 and 1e-2 erratic (seed spread
  0.05-0.07): the best sits next to an instability. At lr 3e-4 the rough field is poor at every decay (0.11-0.15).
- Turbulence increment, 400k pairs, lr 1e-4: 3e-3 -> 0.113, 1e-2 -> 0.094 (best), 1.5e-2 / 2e-2 -> 0.096 / 0.098, 3e-2 -> 0.108.
- Turbulence increment, 100k pairs: lr 5e-5 best at 2e-2 to 3e-2 (0.180); lr 1e-4 still improving at 1e-1 (0.195). 25k pairs, lr 1e-4: best 3e-2.
- CIFAR-100 (bench/cifar.py): 1e-3 per step (77.6 %), 3e-3 about equal.
The best decay depends jointly on lr, data size, run length and roughness (no single formula fits the calibration sweep), and no online rule
tested holds it (hypergradients drive it to zero; clamp-fraction and multiplier-quantile rules see their signal too late or too weakly).
The class default stays 0: the value is given explicitly per task family.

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
