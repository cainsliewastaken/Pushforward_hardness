# Knowledge-admin delta audit: A1-T-asym, contract v3

Auditor role: knowledge admin (charter §7). I did not write the contract. No runs, no edits except this file.

Read:
- the "v3 changes" table, §3 (D0), §4 (the frozen predictions), §5 (the delta), §6 and the Lookups;
- `calib/proj/asym_check/provenance.txt` and `check.json`. The check ran at commit a358ee1 with a clean tree, `PROVENANCE UNCHANGED` and `A1TASYM CHECK OK`. Its predictions file has md5 7a0a52be…, and the pilot `results.json` md5 equals the pinned b4d03042…. κ = 0.8440 and the C4 share 0.1666660 are in `check.json`, as v3 cites them.

VERDICT: BLOCK. There is one fix (A): the predictions are frozen by commit but not pinned by md5. Everything else passes.

## D0 (dedupe of the saved full array, CPU only)

- **Inputs: met.**
  - The only input is `coeffs/d_soap_D_K32_full.npy`. Its md5 is checked against the pilot manifest (4e19aff1…), and the pilot `results.json` against the pinned b4d0304246309797baa13dc571fe59bc.
  - No other input is used. The tokens are not needed, since grouping is by the coefficient values.
- **Wrapper: met by reference.** `run_a1tasym_d0.sh` follows the `run_a1tasym_check.sh` standard (md5 97418683… as run at a358ee1): commit, clean tree, md5s, START/END, the import subset check, REPRO recorded, and the dtype. The output `d0.json` has a manifest.
- **Predictions: not pinned (fix A).** They are "fixed now" inside the contract, but no file is named as D0's frozen predictions. Nothing requires that file to be committed at HEAD with its md5 pinned and checked by the wrapper, as was done for `results.json` (YRESMD5).

## §5 (order 128)

- **Inputs and provenance: met (unchanged from v2).** The `tensors/` inputs are md5-checked against the pilot manifest. `run_a1tasym_hi.sh` follows `run_a1s1a.sh` (68bfb046…). The new outputs (the position-0 vectors, 2.4 GB) fall under the `$YOUT` manifest.
- **Predictions: not pinned (fix A).** The v3 block `PREDICTION_INPUTS_V3` is "frozen with this contract's commit (md5 logged by the §5 wrapper)". Logging is not pinning: a changed contract committed before the run would be logged, not caught. v2's frozen PR (commit 4d7c950, file md5 7a0a52be…) is scored too, so it needs the same pin.

## Labels of the facts produced

- **The §5 SOAP fact** ($\hat\rho$ of $d_{\rm SOAP}$ to order 128 on D and F) goes to `knowledge/inbox/` with "1 seed, 1 state, preliminary" (scope line, §6): met. Use the full form "1 seed (5), 1 state (CE θ_150, rate 0.025), preliminary", as in F10–F13.
- **D0's result goes only to `active/inbox/`.** But its measured parts are facts about SOAP's step at this state:
  - the number of distinct position-0 functions $G$;
  - the dominant function's share of $n_k^2$;
  - its E4c pole angles.

  Improvement 1 below routes them.
- The S3 statement "exact for identical functions; the occurrence is probable" is scoped correctly.

## Rubric (my items)

- **R-H11: PASS.** Every result is labelled 1 seed, 1 state, preliminary.
- **R-H12: FAIL**, fix A only.
- **R-H14: PASS.** v3 has new content (an explanation, D0, new predictions) after a D3 outcome. It is not a return without change.
- **R-S1: PASS.**
- **R-S2: PASS.** Infeasibility stays "under H-lc". T2(f)'s "only mechanisms" is withdrawn. $K_{\rm rt}>32$ is stated as required by the measurement, not implied by the model.

## Required fix

A. **Pin the frozen predictions before each run.**
- Name the frozen predictions file for D0 and for §5: either the v3 contract file in `active/inbox/`, or separate predictions files.
- Each wrapper requires the file to be committed at HEAD and aborts unless its md5 equals a pinned value (for example `YPREDMD5`, recorded by the main agent at commit, like `YRESMD5`).
- §5 also pins v2's predictions file at 7a0a52be881942fafb7315f76df3bf0c (the md5 logged in `asym_check/provenance.txt`), because it scores v2's PR as frozen.
- Put both md5s in the D0 and §5 commands.

## Improvements (not blocking)

1. Send D0's measured values on $d_{\rm SOAP}$ (the $G$, the shares at $k$ = 16, 24, 32, and the E4c pole angles and modulus ratio) to `knowledge/inbox/` as well. Label them 1 seed (5), 1 state, preliminary. They would be added to F10 as a note, not a change.
2. For D0, record REPRO as "recorded; not required", as the check did.
