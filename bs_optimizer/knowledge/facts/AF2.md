# AF2. Pooled measured gain from step 105 on: CE 0.038–0.241, MSE 0.016–0.741 (Adam's 1−β₁ = 0.1)
Area: adam

Seed 5, rate 0.003; pooled per tensor, prior = Adam's first moment. Compare Adam's $1-\beta_1=0.1$.
Stand-in: the pooled weight-basis estimator $1-\sum\varsigma^2/\sum\nu^2$ (theory/THEORY.md Theorem 4.4(2) and Theorem 4.6 (formerly ESTIMATORS E4), label 2026-11-29), not BEST_STEP Theorem 12's per-kernel-mode $\chi_k$ (proved for squared error only), so on CE it has no theory counterpart.
Run: `$SCRATCH/hn_logs/bso_diag/` (commit not recorded).

Records (contracts, submissions and runs this fact was taken from): `bso_diag/ce-adam-0.003.log`
