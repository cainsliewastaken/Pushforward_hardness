# Code audit: A1-T-asym scripts (a1tasym_check.py, run_a1tasym_check.sh, a1tasym_hi.py, run_a1tasym_hi.sh)

Auditor: independent code reviewer; I did not write the code. Review by reading only (no Python here). `bash -n` passes on both wrappers.

Read:
- `proj/A1-T-asym_contract_v2.md` §3, §5 and §6;
- `proj/A1-T-asym_predictions.md` (local md5 7a0a52be881942fafb7315f76df3bf0c, the committed value);
- `proj/A1-T-asym_derivation.md` §7 (e)/(e′) and §10 (rule PR);
- `calib/asym_v2_consolidated.md`;
- the four scripts, plus rootR.py, series.py and yardstick_seq.py.

Pilot layout as in `code_audit_a1s1a.md`.

```
VERDICT: NOT READY. 1 BLOCKING, 12 minor.
B1  C3 model M3: (A1, A2) at a grid point is not the NNLS solution: a one-term fallback can be taken where the
    unconstrained solution is feasible, so the M3 fit and the BIC selection can differ from the fixed procedure
```

## 1. BLOCKING

### B1. M3's non-negative fit is not NNLS per grid point (a1tasym_check.py:237-245)
- **What the contract fixes** (§3, C3): at each $(b_1,b_2)$, "$(A_1,A_2)\ge0$ by non-negative least squares on $n_k^2$ with weights $n_k^{-4}$". The grid point is then chosen by least squares in $y$.
- **What the code does:** it builds three candidate arrays over the whole grid:
  - the unconstrained solution where it is feasible;
  - $(s_1,0)$;
  - $(0,s_2)$.

  It takes the $y$-RSS minimum *across all three*. So at a grid point where the unconstrained solution is feasible (and is therefore the NNLS solution), a one-term fallback can still be chosen. Where it is infeasible, the boundary is chosen by $y$-RSS instead of by the NNLS objective.
- **Effect:** M3's RSS can be lower than the fixed procedure's. That can change BIC selection, the predicted ratios and the C3 verdict.
- **Fix** (replace `cand`/loop at :237-245):
  ```python
  feas = (A1 >= 0) & (A2 >= 0) & np.isfinite(det) & (det != 0)
  # NNLS objective sum (1 - a1 g1 - a2 g2)^2 = n - 2 a.T + a'Sa; the one-term optima lower it by T1^2/S11 and T2^2/S22
  use1 = (T1 ** 2 / S11) >= (T2 ** 2 / S22)
  a1 = np.where(feas, A1, np.where(use1, s1, 0.0))
  a2 = np.where(feas, A2, np.where(use1, 0.0, s2))
  r = rss_y(a1, a2); i = int(np.argmin(r))
  best_rss, best_par = float(r[i]), (float(b1[i]), float(b2[i]), float(a1[i]), float(a2[i]))
  ```
  Then drop the `for a1, a2 in cand` loop.

## 2. Rules checked against the predictions file and the contract (met unless noted)

| Rule | Where | Status |
|---|---|---|
| **Step P before any vector:** PREDICTION_INPUTS parsed and `pred.json` written before `results.json` or any `.npy` is opened | check.py:268-277 | met |
| **Rule PR:** each logged $\hat\rho$ in its own regime (decaying if >1); $\alpha_{\rm eff}=\max(0,\Delta\ln\hat\rho/(s_{24}-s_{32}))$; $\ln\rho_\infty=\ln\hat\rho_{32}-\alpha s_{32}$; E1 in the regime of $\rho_\infty$; E2 $=\rho_\infty$ | check.py:131-142 | met. Spot-checked by hand: d_soap D gives α 1.254 / ρ∞ 2.263; lbmin start 1.756 / 0.852; pcg2 raw −0.042 → 0, ρ∞ 0.8394. All match the table. |
| **$s_K$ exact:** fit range $k\in[(K+1)//2,K]$ (= `arange(len//2,len)` with len K+1); $j_k=k-7$ or $k$ | check.py:66-72 | met. 13 points/182 at 24 and 17 points/408 at 32, as Deriv. (e). |
| **E1** = `rootR.radius_from_norms` on the prefix of length K+1 | check.py:79-83 | met |
| **E2:** LS of $\log n_j$ on $(1,j,\log j)$ through the distinct envelope-selected $j_k$ over the E1 fit range; $\rho=e^{-{\rm coef}_j}$ | check.py:103-119 | met (Deriv. (e′)). Returns NaN with fewer than 3 distinct points, which is scored as a miss. |
| **Hit** $\lvert\ln(\text{pred}/\text{meas})\rvert\le0.01$ | hi.py:222-228 | met (hardcoded; m5) |
| **E2 scored** at the 6 points with `scored_E2` true, out of 24, pass at 18 | hi.py:225-234 | met |
| **E1** reported at all 7, out of 28, no pass rule | hi.py:223-224, :235 | met |
| **C0:** md5 of all norm vectors and the full array vs manifest; lengths; dtype logged; K24 = K32[:25] to 1e-12; start_zero zeros; rootR vs logged and vs numpy port to 1e-10, actual maxima logged; point names | check.py:279-344 | met. The regex `rho(\d+)` ignores any extra key. start_zero uses `> 1e-300`, not `!= 0` (m1). |
| **C1:** $j_k$ in the fit ranges of 24 and 32; ≥90% at the 5 named points; per-point misses reported | check.py:346-365 | met |
| **C2:** $\hat\rho_{K'}$ for K′ = 20..32 from prefixes; 12 steps; classes; ≥6 of 7 | check.py:367-391 | met. "Total change ≥1e-3" is read as a decrease, which H-lc implies. Second differences are computed for k = 3..31, since k = 32 would need $e_{33}$ (m2). |
| **C3:** fit on k = 8..24 using $n_{0..24}$ only; M0; M1 (α clipped to [0, 1.5], refit); M2 (u 0..0.30, v 0..0.50, step 0.005, recurrence, linear LS); M3 (grid $b_{M0}\pm0.30$ step 0.002); BIC with p = 2, 3, 4, 4 and n = 17; predicted ratio from measured $n_{\le24}$ + predicted $n_{25..32}$ over the measured $\hat\rho_{24}$; per-point tolerance and overall rule | check.py:154-253, :393-424 | met except **B1** |
| **C4:** top-1 (seq, pos) share < 0.5; sequences for half ≥ 3 (cumsum count correct); fastest sequence (min per-seq $\hat\rho_{32}$, E1) share < 0.2; κ and the 2-dim fraction reported, not scored; YC4 = 0 skips it | check.py:426-475 | met |
| **§5 orders:** one series to KMAX; 24, 32, 48, 64, 96, 128 from prefixes; check (i) on the first 33 entries at 1e-12; check (ii) with s = 1.1 and 3 on chunk 1 of D, tolerance 1e-9, higher orders excluded | hi.py:179-213 | met |
| **§5 stops:** projection > 900 s → exit 5; peak > 60 GB → exit 6, "halve YCHUNK and repeat" | hi.py:159-177 | met. The projection counts 37 chunk-series against the 35 actually run, so it is conservative. |
| **Inputs:** the 7 tensors (θ150, directions) and 7 K32 norm vectors vs pilot manifest; data redrawn with seeds 31001/31002, default dtype float32, as in 1a | hi.py:53-69, :139-147 | met |

## 3. Wrappers: md5 pins, aborts, provenance, import subset check

**run_a1tasym_check.sh**
- **Aborts:**
  - non-empty YOUT (:11);
  - dirty `bs_optimizer` (:34);
  - predictions file untracked or different from HEAD (:35-36);
  - results.json md5 ≠ YRESMD5 or ≠ the predictions header (:37-40).
- **Provenance:** host, image digest, Y*, REPRO OK/FAIL (recorded, not required), git commit, branch, clean listing, and md5 of the script, the program, rootR, the predictions file and results.json, with START = END. Matches §3 fix A and note 7.
- **Import subset check:** real paths and an exact `$2==path`, as in dccb369. The program logs `import md5 <h>  <realpath>` (check.py:433-435), which the sed pattern parses.

**run_a1tasym_hi.sh**
- **Aborts:**
  - non-empty outputs (:9);
  - dirty tree;
  - check_repro not 1.3642;
  - predictions not committed at HEAD;
  - results.json md5;
  - `--verify-inputs` (tensors/ and K32 norms vs manifest).
- **Provenance:** GPU, image, Y*, seeds, series dtype, check_repro log and its ARM line, and START md5 of the wrapper, hi, check (imported), rootR, series, yardstick_seq, the predictions file and results.json. Matches §5 fix B.
- **Import subset check:** as above; hi.py logs at start and end (:134-136, :244-246).

## 4. Crash, indexing, dtype and collision review

- **Indexing:** orders 0..K hold throughout. Every prefix is `nk[:K+1]`, and the fit ranges match `rootR`.
- **Dtype:** C0 reads float64 vectors and checks them. Series in hi.py are float64; θ and the directions are cast to float64 on load, which is exact whether the pilot saved float32 or float64. rootR is always float64.
- **JSON:** numpy float64 is a float subclass, so it serialises; inf and nan are written as Infinity/NaN.
- **File collisions:** none. hi.py writes `coeffs/<pt>_<set>_K<KMAX>_{norms,seqpos_sq}.npy`, which is unique per test. The smoke writes no coeffs. The check writes `pred.json`, `check.json`, `manifest.json` and `check.log` into an empty YOUT.
- **Crashes:**
  - M3 `best_par` is never None, because the one-term fallbacks are always finite and positive.
  - hi.py:214 `max(... for K in rr)` raises if check (ii) excludes everything above order 23 (m8).

## 5. Minor findings

- **m1.** start_zero test (check.py:328): use `np.any(z[1:] != 0)`. The contract says $n_k=0$.
- **m2.** C2 second differences cover k = 3..31, not 3..32 (32 would need $e_{33}$). Log that the range is 3..31.
- **m3. Predictions md5 not pinned.**
  - Neither wrapper pins the predictions md5 (7a0a52be…, commit 4d7c950). "Committed at HEAD" would also accept a later edited and re-committed file.
  - Note 3 puts the md5 into the commands and the check log. The log has it (check.py:265); a pin would make the blind status mechanical.
  - Fix: add `YPREDMD5` and `[ "$(md5sum < "$PRED_ABS" | cut -c1-32)" = "$YPREDMD5" ] || abort` in both wrappers.
- **m4.** The hi wrapper does not check the predictions header `RESULTS_JSON_MD5` against YRESMD5, as the check wrapper does. Copy :38-40.
- **m5. Scoring constants hardcoded.** hi.py hardcodes 0.01, 18, 24 and 28 instead of reading `hit_tol_ln`, `pass_E2` and `report_E1` from the block. The values agree today; read them from `inputs` so the rule is exactly the committed one.
- **m6.** If check (ii) excludes orders, `E2_of < 24` reports FAIL rather than "not scorable", and `E1_of` stays 28. Report `E2_pass: None` with the reason when `n_E2 < 24`, and set `E1_of` to the actual count.
- **m7.** hi.py recomputes PR from YPRED instead of loading the check's `pred.json`. They are the same code only if a1tasym_check.py is unchanged; md5s are in both provenances. Optional: compare against `$YCHECK/pred.json` and flag any difference.
- **m8.** hi.py:214 `max()` on an empty `rr` if `kok < 24`. Guard it: `kmax_used = max(...) if rr else None`, and skip `stab`.
- **m9. `git ls-files`/`git diff` on a resolved path** (check :35-36, hi :36).
  - `PRED_ABS` is a `readlink -f` path under /global/u2, while `GITDIR` is under ~ (/global/homes symlink). Git normally resolves the worktree's real path, so this should work. If not, it fails closed (false ABORT).
  - Verify once on Perlmutter (read-only), or pass the path relative to `GITDIR`.
- **m10.** The hi.py manifest covers `coeffs/` only (§5: "manifest of `$YOUT`"). `run.log` is written by the wrapper afterwards, so at least add `verify_inputs.log`, or say "manifest of coeffs/".
- **m11.** The check's import list is logged only at the end, so it is empty when C0 fails (exit 4). That is harmless, since the wrapper exits 6 anyway.
- **m12.** C4 loads per-order slices of a 2.2 GB memmap and computes 1024 per-sequence radii through torch rootR. That is fine on CPU in ~minutes; noted for the time estimate.

## Delta check (B1, m3, m4)

**READY. 0 blocking.**

- **B1** (a1tasym_check.py:237-245): correct, and it is the exact replacement. Each grid point now gets the NNLS solution:
  - where the unconstrained solution is feasible, that solution;
  - otherwise, the one-term optimum with the lower NNLS objective.
  
  The grid point is then chosen by y-RSS. NaN or zero-determinant points fall to the fallback. `best_par` is always defined.
- **m3:** correct. Both wrappers abort on a predictions md5 other than 7a0a52be…, before the HEAD test (check :35-36, hi :36-37).
- **m4:** correct (hi :41-42, the same pattern as the check wrapper). `bash -n` passes on both wrappers.
- **Unapplied minors:** none blocks the run. Before the first run, do one read-only, no-compute check of m9 on Perlmutter: `git -C ~/Pushforward_hardness ls-files --error-unmatch "$(readlink -f <predictions file>)"`. If git rejects the resolved path, both wrappers falsely ABORT. That failure is safe, but it wastes a launch. The rest (m1, m2, m5–m8, m10–m12) can wait.
