# Knowledge-admin delta audit: A1-T-asym, contract v2

Auditor role: knowledge admin (charter §7). I did not write the contract. No runs, no edits except this file.

Read:
- the v1→v2 diff and the "v2 changes" table;
- §3 "Protocol" and C0, §5 (inputs, checks, provenance), §6 and §8.

The local pilot `results.json` has md5 b4d0304246309797baa13dc571fe59bc, which matches the pinned value.

VERDICT: PASS

## Fixes

| Fix | v2 | Status |
|---|---|---|
| A. Provenance of the check run | `run_a1tasym_check.sh` runs outside the image, modelled on `run_a1s1a.sh` (68bfb046…). It aborts on a dirty tree, an uncommitted predictions file, a non-empty output directory, or a `results.json` md5 other than the pinned value. `provenance.txt` holds host, image digest, commit and branch, and the clean-tree listing. A START block lists the md5s of the wrapper, `a1tasym_check.py`, `rootR.py`, every imported bench file, the predictions file and `results.json`. Then come the import subset check and an END block identical to START. C0 checks every vector, and the full array if C4 runs (4e19aff1…), against the manifest. `check.json` carries its own output manifest. | **Met** |
| B. §5 follows `run_a1s1a.sh` | Item by item: no reuse of `$YOUT`; host, pid, GPU, image, Y* and seeds; the check_repro log and ARM line, with an abort unless end/floor is 1.3642; START/END with the clean tree and md5s; the import subset check by absolute path; `PROVENANCE UNCHANGED`. The `tensors/` inputs (`theta_150`, `d_soap`, `start_lbmin`, `start_pcg2`, `run_*_chk1`) are md5-checked against the pilot manifest before any computation, and all are present in that manifest. The output `results.json` carries a manifest. | **Met** |
| C. The H-lc qualification | §8 D1: "outside $R$ **under H-lc** … checked by C2 up to the measured order and assumed beyond it … never as a certificate". D2 keeps the label "checked to order $K_{\max}$". T2(c) and C2 are consistent with this. | **Met** |

## New traceability gaps

None.

The contract asks the knowledge admin to confirm before §5 that the 1a series ran in float64. **It is confirmed.** In `bench/a1s1a.py` (md5 5b9155a5…, the version in the run's import list):
- the state is cast with `d64` to `th64`;
- `root_test` takes `th64` and `dS64`;
- the norms are documented as float64 (line 115);
- `loss_on` and `run_lbfgs` both act on `th64`.

The F10–F13 common provenance records the same. So a failure of check (i) would be a theory or code issue, not a provenance one.

## Not blocking

- The `<predictions file>` placeholder in §6 is acceptable, because the wrapper records the file's md5 and requires it to be committed at HEAD.
- The 2b-led point rule in D1 ("measured, not derived") is scoped correctly.
