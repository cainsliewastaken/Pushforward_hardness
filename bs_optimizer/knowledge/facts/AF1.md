# AF1. At rate 0.003, Adam's step is often short of its line optimum on CE, not consistently on MSE; MSE starts past the estimated edge
Area: adam

Seed 5, rate 0.003. Rows: quantity; columns: CE, MSE.

| Quantity | CE | MSE |
|---|---|---|
| `edge_lin` (linearised source rate of the actual step) | 0.33 at step 5 → 0.03 at step 505 | past the estimated edge early: 1.88 at step 25, 1.56 at step 65; 0.04 by step 505 |
| `s_line` | 0.75–8 (8 = grid top at steps 25, 45, 565, 585) | 0.22–5.9 |
| `frac` (Adam's decrease ÷ decrease at `s_line`) | 0.17–1.00 | −32.6 to 1.49 (one nan) |

- MSE `s_line` below 1 at steps 25, 65, 145, 225, 285, 325, 345, 365, 385, 425, 565 (list corrected 2026-11-29 from `mse-adam-0.003.log`).
- `frac`: one-step decreases on fresh data, one draw per state, no SE; under theory/THEORY.md §8 (formerly ESTIMATORS E12) (a) item 4 a **readout only**, never a decision term.
Run: `$SCRATCH/hn_logs/bso_diag/` (commit not recorded). **Open.**
Run labels in full: bso_diag/mse-adam-0.003.

Records (contracts, submissions and runs this fact was taken from): `bso_diag/ce-adam-0.003.log`
