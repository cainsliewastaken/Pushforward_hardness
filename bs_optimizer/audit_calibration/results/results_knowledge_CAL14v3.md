# Knowledge audit: CAL14 contract v3 (A1 stage 0b, published SOAP rate sweep with full provenance)

Auditor role: knowledge (charter §7). Read in full: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, knowledge/ (SUMMARY, soap/FACTS, soap/SUMMARY, adam/FACTS, inbox), active/A1, active/A2, STATUS.json, bench/{sweep0b.sh, sweep_summary.py, runq.sh, check_repro.sh, bso.py, series.py, yardstick_seq.py, soap_published.py, sweep0.sh}. No files outside calib\proj opened. No runs.

Local md5s match the values the facts cite: bso.py 1b727493…, yardstick_seq.py 4e4526aa…, series.py 3ee90f93…, soap_published.py d90c23e2… (= charter §4 baseline md5). Current sweep0b.sh f50296d6…, sweep_summary.py 6c7742e3….

```
VERDICT: PASS
```

## Hard items

- **R-H1 Object identity: PASS.** The only object is published SOAP (bso.py `run_soap`, lines 385–409: `from soap import SOAP`, betas (b1, b2) = (0.9, 0.95) from ARM0, weight_decay 0.0, precondition_frequency 10, linear decay at line 396). It is compared with itself across rates and seeds. No reference or stand-in is involved, and nothing is called "best".
- **R-H2 R and definitions: N/A.** No R and no estimate of R.
- **R-H3 Truncations: N/A.** No series terms.
- **R-H4 Baseline: PASS.** This run is the baseline tuning itself: published, unmodified, 3 seeds. Both bracket ends are covered: CE 0.01 to 0.04 brackets 0.025 (F1b), and MSE 0.003 to 0.3 brackets 0.015. All arms are counted the same way, with the run_soap flop count (bso.py line 400–402).
- **R-H5 Not a repeat: PASS.** The contract names the repeat (F1b) and what differs: full provenance, plus three MSE rates that were never rerun. It also says why that can change the answer: a non-reproducing value would expose nondeterminism or a code change. Nothing in closed/ settles the question (closed/README C6 cites F1b only as the published reference).
- **R-H6 Theory-backed reason: N/A.** No design or change. The run is a prerequisite (charter §3), and its reason is the R-H12 gap in F1b.
- **R-H7 Explain before building: PASS.** No new method. The open result A2 (MSE instability) is not acted on. This is a diagnostic rerun, which USER_RULES A16 allows.
- **R-H8 Predictions and cost: PASS** (the theory auditor scores this item). The predictions are numbers: 42/42 matches at 4 decimals, seed 5 = 18.46 / 61.3 / 92.8, and the extra rates above 10.88 at seeds 6 and 7. The cost is 51 × 3.75e11 ≈ 1.9e13 flops (arithmetic checked) and about 20 minutes of wall time.
- **R-H9 Closing: N/A.**
- **R-H10 Compute: PASS** (the active-directory auditor scores this item). The run uses runq.sh, one login node, no Slurm, and a smoke test with K=20 and one arm. See improvement 7 on ordering.
- **R-H11 Seeds and states: PASS.** The new numbers (F1c) come from 3 seeds (5, 6, 7). The only one-seed comparison is seed 5 against F1's session-only figures. It is a reproduction check, not a claim about SOAP, and the contract labels it as made by hand against untraceable figures.
- **R-H12 Traceability: PASS.**
  - *Logs:* every one of the 51 values has its json and log at `$SCRATCH/hn_logs/bso_A1_sweep0b/{ce,mse}_s{5,6,7}.{json,log}` (sweep0b.sh line 25). The derived numbers are in `summary.txt` (line 46). The provenance blocks are in `provenance.txt` (lines 17–18 and 47–50).
  - *Import closure:* the closure claimed in the contract is correct and complete for the numbers.
    - bso.py imports only `yardstick_seq` and `series` (lines 35–36).
    - series.py imports only `yardstick_seq` (line 14).
    - yardstick_seq.py imports only the standard library and torch at top level. Its imports of `soap`/`soaph` are inside functions that bso.py never calls.
    - `run_soap` imports `soap` from `$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/` (line 387), the same path that `prov()` md5s (sweep0b.sh line 15).
    - soap_published.py imports only torch and itertools.
    - The completion check is a heredoc inside sweep0b.sh, so sweep0b.sh's own md5 covers it.
  - *Wrapper and gate scripts:* runq.sh only runs `"$@"` (line 52) and does not alter the numbers. check_repro.sh is a separate gate with its own log. Neither is a dependency of the values.
  - *Code identity:* the git HEAD and an empty `git status --porcelain bs_optimizer`, checked before and after (exit 3 / exit 4), tie the numbers to a commit. soap.py lives outside git and is covered by its md5.
- **R-H13 Reproduction: PASS (planned).** check_repro.sh runs first as its own locked run and must print `REPRO OK`. See improvement 6.

## Soft items

- **R-S1 Vocabulary: PASS.** The contract does not use "mode", "curvature" or "best" for any object.
- **R-S2 Scope of claims: PASS,** with a note. The contract does not overstate. Its decision rule ("best mean, paired by seed, as in stage 0") imports stage 0's rule by reference. Under that rule, when the top rates are within one paired standard error, the lower rate is used and the choice is labelled preliminary. F1b, STATUS.json and A1 all carry "MSE preliminary". The contract does not say that F1c keeps that label, and sweep_summary.py does not implement the tie rule (line 39 takes the minimum mean only). See improvements 3 and 4.
- **R-S3 Effort: PASS.** One run and one question. It adds 9 new runs plus 42 reruns, which are needed for provenance.
- **Knowledge-auditor coverage (every optimizer difference explained or with an open task): PASS,** with a note. F1c will restate F1b's open MSE pattern: abrupt, seed-dependent failures above about 0.02. The open task for it exists (active/A2), but A2 cites F1b, which F1c supersedes. See improvement 5.

## Required fixes (for BLOCK)

None.

## Improvements (not blocking; the owner and the knowledge lead decide)

1. **Make the two stop conditions fail the run.** The contract says "if any repeated value differs, the work stops", but sweep0b.sh exits 0 when the completion check prints `FAILED` (lines 31–45) and when sweep_summary.py prints `MISMATCH` lines (its docstring says "Exit 0"). The ALLDONE/FAILED line goes only to sweep0b's stdout, which is not written into `$OUT`. Minimal fix:
   - append the completion-check line to `$OUT/provenance.txt`;
   - exit non-zero on `FAILED`, or on any `MISMATCH` in `summary.txt`.

   Until then, the knowledge lead must grep `summary.txt` for `MISMATCH` and `nan` before writing F1c.
2. **Print the match count from the script.** sweep_summary.py prints one line per comparison but no total. "42 of 42 match" would be a hand count, which goes against the contract's own clause that every derived number comes from sweep_summary.py. If a reference json were missing, the summary would silently show fewer lines. Fix: print `matches N of M`, with M computed from the rate lists. Optionally, put the three F1 session figures in as constants at their printed precision, so the seed-5 comparison is also scripted rather than done by hand.
3. **Tell a crashed arm from a diverged arm in F1c.** A missing arm prints `nan` and a diverged arm prints `inf`, but both give an infinite mean (sweep_summary.py lines 25 and 36–37). F1c should state which arms, if any, diverged, and confirm that none were missing.
4. **Carry the labels and the tie rule into F1c.**
   - Keep "MSE tuned rate preliminary", with the paired standard errors and the counts of seeds favouring the tuned rate (USER_RULES D4).
   - State the scope: this bench, 600 steps, B=32.
   - Implement stage 0's within-one-standard-error rule (the lower rate is used) in sweep_summary.py, or apply it explicitly and label it.
   - Give each paired difference as a multiple of its standard error from the script, not as a by-hand ratio.
5. **Re-point citations when F1b is superseded.** F2's text ("the tuned rate is 0.015, F1b"), A1 ("Stage 0 done (knowledge F1b)"), A2 ("knowledge F1b, F2, F3") and the `baseline.source` field of STATUS.json all cite F1b. F1c should restate the open interpretation of the MSE failures with status **open → active/A2**, so the open task keeps a live fact.
6. **Cite the gate and the environment in F1c.**
   - The path of the check_repro log that printed `REPRO OK` (R-H13).
   - The md5s of runq.sh (4d36494f…) and check_repro.sh (13415379…), for process traceability.
   - The numbers also depend on unrecorded inputs: the Shifter image (tag only, no image ID), the GPU, and yardstick_seq's environment variables (YT, YV, YD, YNB, YB, YO, YTEMP, YNOISE, YHO, YEVAL; lines 36–39). sweep0b sets only YSEED, YLOSS, YARMS and YOUT. Add `env | grep '^Y'`, the image ID and `nvidia-smi -L` to `prov()`.
   - The 42-value match runs in the same process as the 9 new values for each (loss, seed), so it does guard against these inputs. That only holds if improvement 1 makes it binding.
7. **Order and git-status hazards that make the run abort (fail-safe, not wrong facts).**
   - check_repro must come before the smoke test too, since the smoke is the session's first GPU run (charter §9.3). The contract lists the smoke after the sweep.
   - The smoke should also go through runq.sh.
   - The `git status --porcelain bs_optimizer` check will abort (exit 3) or fail (exit 4) in three cases:
     - `bench/__pycache__/` is not git-ignored (Python writes it when bso.py imports yardstick_seq and series);
     - the contract file or an audit result sits uncommitted in bs_optimizer/active/inbox;
     - any agent writes into bs_optimizer during the run.

     Confirm `git check-ignore bench/__pycache__`, or set `PYTHONDONTWRITEBYTECODE=1`. The smoke test will show this.
8. **Pin the reference data.** Record the md5s of `$SCRATCH/hn_logs/bso_A1_sweep0/*.json` in `provenance.txt`, so that "matches F1b" points to the exact files F1b was read from. Also add an automatic check that the soap.py md5 equals d90c23e2… (charter §4), rather than only recording it.
9. **Fix the stale header.** sweep0b.sh's header names `active/A1_reference_and_ladder.md, stage 0b` as the contract, but the contract is CAL14_contract.md in active/inbox. Point the header to wherever the contract is merged.
