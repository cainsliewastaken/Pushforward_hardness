# Knowledge-admin delta audit: A1 stage 1a, contract v5

Auditor role: knowledge admin (charter §7). I did not write the contract. No runs, no edits except this file. Read: my v4 verdict, contract v5, the v4→v5 diff, AUDIT_RUBRIC, `bench/stepgap.py` 144–170, `tf_check.py` `radius` (lines 172–180). The proj copy of `tf_check.py` has md5 e6ac4df67602e01651ee5bd404af6394, matching the main agent's figure for the Perlmutter copy and the md5 pinned in v5.

VERDICT: PASS

## v4 required fixes

| Fix | v5 | Status |
|---|---|---|
| A. Validate the reported values | Step 5 compares `radius` with **the $\hat\rho$ saved by the run**, to 1e-10 relative, inf with inf. Step 1 checks the `coeffs/` md5s against the run's record. Step 2 reruns `rootR` before importing `tf_check.py`. | **Met** |
| B. `ceiling` settings | The five bullets match `stepgap.py` exactly: the grid and 1500 iterations (146, 149); `randint` minibatches of 256 from the global RNG (150); the edge checked on `xL[:256]` every 10 iterations, projected to 0.999 (154–160); the final rescale on all of `xL` (162–165); the rate chosen by `loss_on` over all of $D$ (166–168). The `lbmin` name now says "capped at 0.999 of the linearised edge". | **Met** |

## Applied improvements: checks

- **Passing a $(K,1)$ norm vector to `radius`: correct.** Line 174 gives `c.reshape(K,-1)` = $(K,1)$, then `sqrt(n**2)` = `n` for nonnegative `n`. In IEEE float64, `sqrt(fl(x*x)) == x` exactly unless $x^2$ underflows ($x<{\sim}10^{-154}$). Exactly-zero norms (start 0) give 0, and the inf rule still works. Everything after line 174 uses only `nk`, so the output is the same as `radius` on the full array, given the same `nk`.
- **2.3 GB on disk: correct.** The full array has 33 orders × (1024·32·256 = 8.39e6) logits × 8 B = 2.21 GB. Each $\theta$ is 82 144 × 8 B = 0.66 MB, so about 0.1 GB covers about 150 files. The norm vectors are 264 B each.
- **Subset check: satisfiable.** Both processes' filtered module sets (`a1s1a.py` and `bench/` imports; plus `tf_check.py` for the validator) are contained in the wrapper's 11-file list.
- **The other improvements are applied:** 2 (abort on a dirty tree, or a `tf_check.py` md5 mismatch, using `tee -a`, before any run); 4 (manifest and overlap count in `results.json`); 5 (md5 pinned); 6 ("independent").

## Rubric

- **R-H11 Seeds and states: PASS.** All numbers are labelled "1 seed (5), 1 state, preliminary" (line 201, line 227). The P3 and P5 probabilities are labelled as predictions.
- **R-H12 Traceability: PASS.** Fixes A and B are met. The validated number is the reported one, and the `ceiling` record is true to the code.
- **R-H14 No stuck loops: PASS.** v5 has new content (V4-1, V4-A, V4-B). No move between directories is proposed.
- **R-S1 Vocabulary: PASS.** No "mode", "curvature" or "gain" in the contract.
- **R-S2 Scope: PASS.** $\hat\rho_F\le\hat\rho_D$ is "not implied", with "independent draws". The `lbmin` fact is scoped away from F8.

## Improvements (not blocking)

1. **Norm-vector length per saved $\hat\rho$.** Most checks compute only order 24, so they cannot save an "order-32" vector. State the rule:
   - save the vector at the highest order computed for that point;
   - pass `radius` the first 25 entries for an order-24 $\hat\rho$, and 33 entries for an order-32 $\hat\rho$.

   As written, a mismatch here would fail the validation, not pass it falsely.
2. **Step 6 tolerance.** Give the tolerance for comparing the full array's norm vector with the saved one, e.g. 1e-12 relative.
3. **"The run's default dtype".** Record it in `provenance.txt` or `results.json`, so that step 2 is reproducible.
