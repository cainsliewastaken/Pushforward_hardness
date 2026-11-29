# Knowledge-admin audit: A1 stage 1a, contract v3 (`calib/proj/A1_stage1a_contract_v3.md`)

Auditor role: knowledge admin (charter §7). I did not write the contract. No sub-agents were used (one contract, a few scripts). Read: CHARTER.md, AUDIT_RUBRIC.md, WORKER_GUIDE.md, `active/audits/v2_knowledge.md` (my v2 verdict), `active/audits/v2_consolidated.md`, `knowledge/SUMMARY.md`, `knowledge/{soap,adam}/{FACTS,SUMMARY}.md`, `knowledge/inbox/README.md`, the contract v3, and from `bench/`: `bso.py`, `series.py`, `stepgap.py`, `yardstick_seq.py`, `sweep0b.sh` (plus `runq.sh`, `check_repro.sh`, and `tf_check.py` `radius`, which the contract cites). STATUS.json A1 row. No runs; no edits except this file.

Not available in `calib/proj`: `diag.py` (imported by `stepgap.py` line 31), `soap.py` (only `bench/soap_published.py`, md5 d90c23e2…, matching F1c's `soap.py`). I could not check what `diag.py` itself imports.

## What knowledge/ already says on this point

- $d^*$ has never been computed; `lbmin` (F8) is the nearest stand-in, capped by the *linearised estimate* of R, inner Adam, one draw, rate 0.02 (soap/FACTS "Not yet computed", F8).
- R along SOAP's own step is known only as estimates (`edge_lin`, order-8 batch `edge_rt`), CE rate 0.02: 0.30/0.24 at step 105; "the true R is defined by the series" is F2's stated open point.
- F2–F9 are all seed 5 at untuned rates (CE 0.02, MSE 0.01); only F1c (CE 0.025) is tuned, 3-seed, full provenance.
- soap/SUMMARY "Unexplained": how much of the attainable decrease SOAP gets → A1; MSE-50 cap problem → A1 and A2.

## Does the task add to it

Yes. Stage 1a produces three things knowledge lacks: (1) $\hat\rho$ of SOAP's own step by the root test at $K_{\rm rt}=24,32$ on 1024/2048 sequences, at the tuned-rate state (F2's open point, one state); (2) whether a checked interior stationary point exists at CE 150 (first object of the theory's kind, or a named stand-in); (3) an `lbmin` value at the tuned-rate state. None repeats a fact: state (0.025 vs 0.02), R (root test vs linearised / order-8 batch) and data size differ, and the contract says why that can change the answer (Lookups, "Tried before"). Item (3) is not the F8 quantity, though (see R-S2 and fix 4).

## v2 findings: fixed?

| v2 finding | v3 | Status |
|---|---|---|
| Fix 1: no output dir / log; `runq.sh` does not capture stdout | Output dir named (line 62), contents listed (lines 63–72). Commands (lines 75–76) still have **no redirect**, and the contract does not say that `a1s1a.py` writes the log itself. `runq.sh` runs `"$@" &` with no redirect. | **Partly fixed** (fix 3 below) |
| Fix 2: md5 list misses `diag.py`; `tf_check.py` dependency | `diag.py` added; rule "every local file imported at run time" stated (line 69). `rootR.py` does not import `tf_check.py` (line 50). But the logged validation "against `radius`" (lines 50, 71) does need `tf_check.py`, and the contract gives it no md5, no git status and no process. | **Partly fixed** (fix 1 below) |
| Impr. 1: rate and horizon | `YLR=0.025 YK=600` in both commands; fail-safe (line 40). | Fixed |
| Impr. 2: `tf_check.py` float64 default / numpy | Port chosen (line 50). Reopened by the validation step (fix 1). | Fixed for `rootR.py` |
| Impr. 3: data seeds | D 31001, F 31002, recorded (lines 44–46). | Fixed (wording: R-S2) |
| Impr. 4: host, GPU, image digest | Line 67. | Fixed |
| Impr. 5: F8 comparison | Ratio prediction removed; Lookups says what differs. | Fixed |
| Impr. 6: stage-2 consequence provisional | Line 113. | Fixed |
| Impr. 7: fact routing | Lines 111–112. | Fixed, but the `lbmin` fact is mislabelled (fix 4) |
| R-S2: branch (b) "beats" | Branch (b) rewritten (line 106). | Fixed |
| R-S2: branch (d) "says which" | "suggests … cannot decide" (line 108). | Fixed |
| R-S2: sufficiency criterion | Out of 1a (line 120). | N/A in 1a |

## Rubric

VERDICT: BLOCK

- **R-H11 Seeds and states: PASS.** Line 110: every number "1 seed (5), 1 state, preliminary"; line 134: produced facts "all preliminary"; line 113: stage-2 consequences provisional until seeds 6 and 7. Theory predictions are labelled as predictions.
- **R-H12 Traceability of facts being entered: FAIL.** Three gaps. Each one alone leaves a reported number that cannot be traced to its scripts and inputs:
  1. **The root-test validation depends on a file with no provenance.** Lines 50 and 71 require the `rootR`-against-`radius` check to be logged and to agree to $10^{-10}$. Every $\hat\rho$ that is reported is accepted on the strength of that check. `radius` lives in `best_step/verification/tf_check.py` (proj copy md5 e6ac4df6…), which is outside the `bs_optimizer/` tree that the clean-tree check covers (`sweep0b.sh` line 14), and it is not in the md5 list (line 69). The contract does not say which process imports it. If `a1s1a.py` imports it, then `torch.set_default_dtype(torch.float64)` (tf_check.py line 18) and `scipy` enter the run's process, which is the exact problem fix 10 removed.
  2. **An unrecorded random input.** `stepgap.py` `ceiling` (lines 144–170) draws its 256-sequence minibatches with `torch.randint(..., device=DEV)` on the **global** RNG (line 150), not a seeded generator. So the `lbmin` start, the L-BFGS run from it, and the `lbmin` fact (line 112) depend on an RNG state the contract neither sets nor records. Its fixed settings are not recorded either: `iters=1500`, Adam rates (1e-3, 3e-3, 1e-2), and the rate check on the first 256 sequences of D. The data seeds (lines 44–46) do not cover this.
  3. **The log is not captured by the commands.** See the v2 table: no redirect on lines 75–76, and no statement that `a1s1a.py` writes stdout and stderr (tracebacks included) to `$YOUT`. `runq.sh` writes only START/END lines to `runq.log`.
- **R-H14 No stuck loops: PASS.** STATUS.json line 10: A1 has no `history` and status "proposed". v3 is a new contract version (fixes plus owner decisions of 2026-11-28), and no move between directories is proposed.
- **R-S1 Vocabulary: PASS.** No "mode", "curvature" or "gain" in the contract; Gauss–Newton is named as such (line 22).
- **R-S2 Scope of claims: FAIL (soft).**
  - Line 112 says the `lbmin` value is "saved so that A6 does not rerun this cell". F8's cell is the decrease **at the line optimum on the fresh set**, inside the linearised estimate, ÷ SOAP's decrease, on stepgap's draws (seeds 2024+5 / 999+5) (FACTS F8, stepgap.py lines 15, 177). Line 45 forbids any line search on F, so stage 1a measures a different quantity: the decrease on F at `ceiling`'s returned step. As written, a non-F8 number would stand in for an F8 cell, and A6 would skip it. This is an ill-defined produced fact; I recommend elevating it to required (fix 4), as the consolidated v2 audit did for a similar case (its conflict 4).
  - Line 46: "D and F are disjoint … (separate generators)". Separate generators give independent draws, not guaranteed disjoint sets. Say "independent draws", or check and log the overlap count.
  - Line 107, branch (c): "SOAP's own step lies outside R" should read "outside R by the root-test estimate at $K_{\rm rt}=24/32$", consistent with the truncation label on line 56.

## Required fixes (for BLOCK), each minimal

1. **Validation provenance.** State that the `rootR`-against-`radius` check runs in its own process (not inside `a1s1a.py`), with its own log in `$YOUT`. Add `best_step/verification/tf_check.py` to the md5 list, and add `git status --porcelain best_step/verification` to the clean-tree check in both provenance blocks. Alternative: validate against a saved file of reference coefficients and radii, and record its md5.
2. **Seed and record `ceiling`'s RNG and settings.** Before `ceiling`, set `torch.manual_seed(<value>)` (or pass a seeded generator), and record the value in `provenance.txt`, together with `iters=1500`, the Adam rate grid, and "rate checked on D[:256]".
3. **Capture the log.** In both commands, add `mkdir -p $YOUT` and redirect `> $YOUT/run.log 2>&1` (inside the `runq.sh` command). Or state that `a1s1a.py` writes stdout and stderr, tracebacks included, to `$YOUT`. The same applies to the validation log in fix 1.
4. **(Soft, recommended elevated) Define the `lbmin` fact.** Name the quantity exactly: the decrease on F at `ceiling`'s step on D, no line optimum, ÷ SOAP's own decrease on F. Label it "not the F8 quantity (no line optimum on F; different draws; rate 0.025)". Change line 112 to "A6 may reuse it only if A6 adopts this definition".

## Improvements (not blocking)

1. **Record imports mechanically.** At the start and the end, write the md5 of every file in `sys.modules` that lies under `bench/` or the SOAP path. `diag.py`'s own imports could not be checked here, and a hand list can miss one.
2. **Say which program writes `provenance.txt`, and how it gets the git commit and the image digest.** `git` may not be available inside the image. A bash wrapper like `sweep0b.sh` works, and its md5 then goes in the list.
3. **Save the inputs and outputs as files.** Save $\theta_{150}$, $d_{\rm SOAP}$, each start and each final point in `$YOUT`, with md5s, about 0.7 MB each in float64. Stage 1b, OH6 and A6 can then start from recorded inputs and do not need to recompute the trajectory.
4. **Fix the remaining `radius` constants as parameters.** Also state the `np.all(env < 1e-280) → inf` rule (tf_check.py line 177) and how an infinite $\hat\rho$ is reported. Say whether $K_{\rm rt}$ is the number of coefficients or the top order: `radius` fits `ks = arange(K//2, K)` over K coefficients, while line 53 writes $[K_{\rm rt}/2, K_{\rm rt}]$. The port has to match.
5. **Compare with F2 under the same convention.** Report $1/\hat\rho$ under F2's `edge_rt` convention as well, and note that F2's nearest cell is step 105 at rate 0.02. It is a different state, not a check.
6. **Label smoke outputs as such.** State that nothing from `bso_A1s1a_smoke` goes to any inbox.

## Knowledge-side note (not about this contract)

F1c lists host, GPU and image digest as contents of its `provenance.txt`, but the `sweep0b.sh` in `calib/proj/bench` (md5 f50296d6…, not F1c's recorded 383a882a…) writes only host, git and md5s. This is either a different file version or another writer. To check against the actual `$SCRATCH/hn_logs/bso_A1_sweep0b/provenance.txt` before stage 1a copies "as sweep0b.sh".
