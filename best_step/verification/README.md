# Numerical checks of BEST_STEP.md (2026-11-27 to 28)

All runs on a Perlmutter login node, Shifter image nersc/pytorch:26.01.01, float64. Summary of results: BEST_STEP.md section 9.

- t49_check.py (run.log, results.json): region from Taylor coefficients (tanh, GELU); Theorem 5 vs an independent minimiser (tanh capped/interior, GELU, no penalty and L2); ties and least-norm limit; batch (Theorems 9, 10, 13) by exact enumeration.
- t49_diag.py: reruns of two cases with finer grids / without beta-continuation (numerical artefacts resolved).
- ce_check.py (ce.log), ce_diag.py: cross-entropy, full data and batch.
- tf_check.py (tf.log): 2-block transformer: region, ties, sampling of the e^{-beta J} measure, cross-entropy. Its L2 and wide-varpi sampling sections are superseded by the files below.
- mala2.py (mala2.log): sampling with a narrow varpi; E J -> 0 at about 2/beta.
- l2fast.py, l2bar.py, l2proj.py, l2slsqp.py (l2slsqp.log): the L2 best step inside the region (edge from LayerNorm/softmax sources, exact edge gradients); the capped optimum did not fully converge (optimizer limitation).
