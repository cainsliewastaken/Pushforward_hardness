# Adam: what has been computed

**Optimizer.** `torch.optim.Adam`, betas (0.9, 0.999), eps 1e-8, rate 0.003 with linear decay. **The rate is untuned.**

**Bench:** as in `knowledge/soap/FACTS.md`. Seed 5, one run per loss, so preliminary.

**Script:** `bench_dev/diag.py` **before** its audit fixes. The pre-fix file was not kept; the current `bench/diag.py` is the fixed version.

**Logs:** `$SCRATCH/hn_logs/bso_diag/ce-adam-0.003.log` and `mse-adam-0.003.log`.

"Line optimum" / `s_line` (`s_best` in the logs) is the best multiple of Adam's own step on fresh data. It is a stand-in, not the best step.

## AF1. Edge of the estimated R and line optimum (measured)

| Quantity | CE | MSE |
|---|---|---|
| `edge_lin` (linearised source rate of the actual step) | 0.33 at step 5, falling to 0.03 at step 505 | past the estimated edge early: 1.88 at step 25, 1.56 at step 65; 0.04 by step 505 |
| `s_line` | 0.75–8 (8 is the grid top at steps 25, 45, 565, 585) | 0.22–5.9 |
| `frac` (Adam's decrease ÷ decrease at `s_line`) | 0.17–1.00 | −32.6 to 1.49 (one value nan) |

*Interpretation (open):* on CE, Adam's step is often short of its line optimum at this rate. On MSE it is not consistently short: `s_line` is below 1 at steps 25, 65, 145, 285, 345 and 365.

## AF2. Measured gain (pooled per tensor; prior = Adam's first moment; from step 105 on)

- **CE:** 0.038–0.241.
- **MSE:** 0.016–0.741.

Compare Adam's $1-\beta_1=0.1$.
