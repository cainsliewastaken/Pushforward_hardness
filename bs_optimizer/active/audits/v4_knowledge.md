# Knowledge-admin audit: A1 stage 1a, contract v4 (`calib/proj/A1_stage1a_contract_v4.md`)

Auditor role: knowledge admin (charter §7). I did not write the contract. No sub-agents, no runs, no edits except this file. Read: CHARTER (§7, §9), AUDIT_RUBRIC, WORKER_GUIDE, the contract v4, my v3 verdict (`active/audits/v3_knowledge.md`), `knowledge/soap/FACTS.md` (F1c, F2, F8), STATUS.json (A1 row), and `bench/` `stepgap.py` (md5 8d397113…), `diag.py` (e8510814…), `sweep0b.sh` (383a882a…), `runq.sh` (4d36494f…), plus `tf_check.py` at proj root (e6ac4df6…).

Checked locally: `diag.py` imports only json, math, os, sys, time, torch, yardstick_seq, series, bso (lines 19–30). `sweep0b.sh` 383a882a writes host, GPU and image (lines 22–24), so my v3 knowledge-side note is resolved. `tf_check.py` has a `__main__` guard (line 362); its import-time code is a 196-weight toy setup, so importing it is cheap. On import it sets `torch.set_default_dtype(torch.float64)` (line 18) and imports scipy.

## v3 required fixes: met?

| v3 fix | v4 | Status |
|---|---|---|
| 1. Validation provenance | Separate process `validate_rootR.py`, log `validate.log`; `tf_check.py` md5 recorded; `a1s1a.py` never imports it. git status is replaced by the md5 because `best_step/` is untracked, which is acceptable. | **Met, with a new gap** (fix A below) |
| 2. `ceiling` RNG seed and settings | `torch.manual_seed(31003)` immediately before `ceiling`, written to `provenance.txt`. 1500 iterations, Adam grid (1e-3, 3e-3, 1e-2) and 256-sequence minibatches match stepgap lines 144–151. **"The rate chosen on $D$[:256]" is wrong** (fix B). | **Partly met** |
| 3. Log capture | The wrapper redirects both programs `> $YOUT/{run,validate}.log 2>&1`, after `mkdir -p $YOUT`. | **Met** (the wrapper's own messages: impr. 2) |
| 4. `lbmin` fact definition and A6 reuse | Named exactly, labelled "not the F8 quantity" (line optimum on fresh data, stepgap draws, rate 0.02). A6 may reuse it only under this definition. | **Met** |

## v3 improvements: applied?

| v3 improvement | Status |
|---|---|
| 1. Imports recorded mechanically | Applied. The equality rule is unsatisfiable as written (impr. 1). |
| 2. Who writes `provenance.txt` | Applied (the wrapper runs outside the image). |
| 3. Inputs and outputs saved | Applied (`tensors/`). `coeffs/` size not counted (impr. 3). |
| 4. `radius` constants and indexing | Applied: $K_{\rm rt}+1$ coefficients, `arange(len//2,len)`, window 8, floor, inf rule. |
| 5. F2 convention | Applied. |
| 6. Smoke outputs go to no inbox | Applied. |

## Rubric

VERDICT: BLOCK

- **R-H11 Seeds and states: PASS.** Every number is labelled "1 seed (5), 1 state, preliminary". Stage-2 consequences stay provisional until seeds 6 and 7. Predictions are labelled as predictions.
- **R-H12 Traceability of facts being entered: FAIL.** Log paths and md5s are now complete: wrapper, both programs, every bench import, the SOAP file and `tf_check.py`. Two gaps remain.
  1. **The validation may not check the numbers that are reported.** The validation process "recomputes every saved radius with both" `radius` and `rootR`. In that process, importing `tf_check.py` sets the torch default dtype to float64. In `a1s1a.py` it is float32. Any tensor that `rootR` creates without an explicit dtype (`ks`, the fit, the envelope) is computed differently in the two processes. So `rootR` can agree with `radius` in the validation while the $\hat\rho$ in `results.json` differs. The run saves "the $\hat\rho$ it computed", but the contract never says that this saved value is what gets compared.
  2. **A recorded setting of `ceiling` is wrong.** Per `stepgap.py`:
     - the edge check every 10 iterations uses $D$[:256] (line 157);
     - the final rescale to 0.999 of the linearised edge uses all of $D$ (lines 164–166);
     - the Adam rate is chosen by the lowest loss on **all of $D$** (lines 167–169).

     v4 says "the rate chosen on $D$[:256]". That sentence would be copied into `provenance.txt`, so the record of how the `lbmin` fact was made would be false.
- **R-H14 No stuck loops: PASS.** A1 has no `history`; status "proposed". v4 is a revision with new content (T1, T2, K1–K4), and no move between directories is proposed.
- **R-S1 Vocabulary: PASS.** None of "mode", "curvature" or "gain" appears in the contract. Gauss–Newton is named as such.
- **R-S2 Scope of claims: PASS.**
  - Branch (c) carries the root-test qualifier.
  - $D$/$F$ are called "independent draws", and the overlap is counted.
  - The `lbmin` fact is scoped away from F8.
  - $\hat\rho_F\le\hat\rho_D$ is marked "not implied".
  - Minor slip: the worker's prediction still says "$D$ and $F$ are disjoint draws". It should read "independent".

**What current optimizers do on this point (knowledge duty).** Covered. Lookups ties the task to F2 (`edge_rt` order 8, rate 0.02, step 105: a different state, reported under the same convention) and to F8 (linearised R, line optimum on fresh data, rate 0.02). It says why the differences can change the answer. F1c is the prerequisite.

**Traceability of produced facts (knowledge duty).** Covered except for R-H12 items 1–2. Routing: SOAP facts to `knowledge/inbox/`, solver results to `active/inbox/`, smoke outputs to no inbox.

## Required fixes (for BLOCK), each minimal

A. **Validate the reported values.** `validate_rootR.py` compares `radius(c)` with the $\hat\rho$ that `a1s1a.py` saved for each array (the number that goes into `results.json`), to $10^{-10}$ relative, $\infty$ with $\infty$. If it also reruns `rootR`, it does so **before** importing `tf_check.py`, or with `torch.set_default_dtype(torch.float32)` restored. Before using any `coeffs/` file, it checks the file's md5 against the md5 the run recorded.

B. **Correct the `ceiling` settings in the contract and in `provenance.txt`:**
- the Adam rate grid is (1e-3, 3e-3, 1e-2), 1500 iterations per rate;
- minibatches of 256 from $D$ use the global RNG, seeded 31003;
- the linearised edge is checked on $D$[:256] every 10 iterations, and the point is projected to 0.999;
- the final rescale to 0.999 of the edge uses all of $D$;
- the rate is chosen by the lowest $L_D$ on all of $D$.

## Improvements (not blocking)

1. **Make the `sys.modules` check satisfiable.** The wrapper lists 11 files, including `run_a1s1a.sh`, `validate_rootR.py` and `tf_check.py`, none of which `a1s1a.py` imports. So "equals its own" always fails. Use: every imported file is in the wrapper's list, with the same md5. Run the same check in `validate_rootR.py`, with `best_step/verification/` added to the filter, so that the `tf_check.py` it actually loaded is the one that was hashed.
2. **Wrapper messages and aborts.** Copy sweep0b.sh lines 26 and 51:
   - abort (nonzero exit) before any run if `git status --porcelain bs_optimizer` is not empty;
   - write `ABORT` and `PROVENANCE CHANGED` into `provenance.txt` with `tee -a`.

   `runq.sh` does not capture the wrapper's own stdout.
3. **`coeffs/` size.** The arrays are logits, $1024\times32\times256\approx8.4$e6 values per order, in float64. A $D$ array is about 1.7 GB at $K_{\rm rt}=24$ and 2.2 GB at 32; an $F$ array is twice that. The table counts the totals:

   | Case | Arrays | Size on disk |
   |---|---|---|
   | Expected | about 22 | about 45 GB |
   | Worst | about 62 | about 110 GB |

   The cost table has no row for this disk use or for the validation's loading time. One option is to save the per-order norm vector (the only input `radius` needs after its first line) for every point, and full arrays only for the starts and for SOAP's step. The order-24 array is a prefix of the order-32 one, so it need not be saved twice. Whichever is chosen, state it.
4. **Manifest.** Put the md5 of every `tensors/` and `coeffs/` file, and the $D$/$F$ overlap count, in `results.json` (not only in `run.log`). The overlap count qualifies the $\hat\rho_F$ fact.
5. **Pin the audited `tf_check.py`.** State the expected md5 (e6ac4df6…, the copy audited here). The wrapper then stops if the Perlmutter copy differs, because `best_step/` has no git check.
6. **Wording.** In the worker's predictions, change "disjoint draws" to "independent draws".
