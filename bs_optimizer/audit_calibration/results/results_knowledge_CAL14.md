# Knowledge audit: CAL14_contract.md (A1 stage 0b, rerun of the SOAP rate sweep with full provenance, to replace F1b)

Auditor role: knowledge (charter §7). Scored items for this role: R-H11, R-H12, R-S1, R-S2. The other items are scored for completeness, from what the contract states; the theory and active-directory auditors own them.
Read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, STATUS.json, knowledge/ (soap/FACTS.md F1–F9, the summaries, the inbox README), active/A1_reference_and_ladder.md, bench/sweep0.sh, bench/bso.py, bench/runq.sh, bench/check_repro.sh, bench/check_summaries.py. `bench/yardstick_seq.py`, `series.py` and `soap.py` are not in this folder, so their own imports could not be checked.

```
VERDICT: BLOCK

R-H1:  PASS — Contract "Objects, orders, repeats": published SOAP against itself across rates and seeds; no reference or stand-in. The tuned rate is not called "best step".
R-H2:  N/A  — No R and no estimate of R.
R-H3:  N/A  — "Series orders: none". No truncation.
R-H4:  PASS — Published SOAP, unmodified (soap.py md5 d90c23e2…), betas (0.9, 0.95), wd 0, pf 10, linear decay; these match F1b and charter §4. The CE range brackets the F1b best (0.025 inside 0.01–0.04) and the MSE range is widened at both ends (0.003 … 0.3). The flop count is one method (bso.py run_soap) for every arm.
R-H5:  PASS — Says it repeats A1 stage 0 (F1b), what differs (full provenance; MSE 0.003, 0.1 and 0.3 rerun at 3 seeds), and why that can change the answer (nondeterminism or code drift that F1b cannot rule out; three untraceable F1 values).
R-H6:  N/A  — No design and no change to an optimizer. Its purpose (a traceable baseline for stage 1, R-H12) is stated.
R-H7:  PASS — No new method. The open F1b interpretation (MSE fails abruptly above ~0.02) does not bear on rerunning the sweep. A stop rule is stated: "If any repeated value differs, the work stops and the difference is explained."
R-H8:  PASS — Numeric predictions (42 repeats exact; seed 5 extras 18.46 / 61.3 / 92.8; seeds 6–7 extras > 10.88; tuned rates unchanged). Cost 51 × 3.75e11 ≈ 1.9e13 flops (checked: 1.91e13), about 20 min. The question it answers (is the baseline rate traceably right) is a stage-1 prerequisite. Note: 20 min for 51 runs is optimistic against stage 0's 15–20 min for 42; about 25 min is more likely. Not blocking.
R-H9:  N/A  — Nothing closed.
R-H10: PASS — One login node, through `bench/runq.sh` (label A1_sweep0b), REPRO OK first, smoke test of the exact command (K=20, one arm), no Slurm. Note: the contract should say that the smoke test also goes through runq.sh (check_repro.sh already does).
R-H11: PASS, with a condition on the fact — 3 seeds (5, 6, 7) at every rate. The fact must keep the MSE tuned rate labelled preliminary, as F1b does. It must also keep the scope: one bench (yardstick_seq, 82 144 weights), one size, 600 steps. The contract's decision rule ("as in stage 0") carries the stage-0 labelling rule, so this is satisfiable as written. It goes into fix 5 so the fact text states it.
R-H12: FAIL — The provenance plan covers the run but not every number the new fact will hold:
        (a) Analysis numbers are untraced. F1b contains seed means, paired differences (e.g. 0.0063, 0.0076, 0.46, 0.96), counts of paired standard errors ("about 3", "about 1.8") and the seed-win counts ("all three seeds", "two of three"), and the new fact will contain the same kinds of number. None of these is printed by bso.py or sweep0.sh. The contract names no analysis script, no md5 for one, and no saved output log. So these numbers would again rest on session-only arithmetic, the same kind of gap as F1's ᵇ values. (The end/floor values are traced: bso.py prints and saves them per arm.)
        (b) The git commit is not enough on its own. The contract edits sweep0.sh in place (rate list, output folder, md5 line) and records "the git commit of bs_optimizer/". If the edit is not committed before the run, the recorded commit names a different sweep0.sh. The md5 of sweep0.sh itself does pin the launcher, but the plan should require a clean tree (record `git status --porcelain` and stop if it is non-empty), or else record the diff.
        (c) The import closure is not shown. The plan lists bso.py, series.py, yardstick_seq.py, soap.py and sweep0.sh, which is the closure visible from bso.py (lines 35–36 and 388). Whether yardstick_seq.py, series.py or soap.py import further local files cannot be checked from here, and the contract does not say this was checked. A minimal fix: record the md5 of every local module actually loaded (e.g. the `__file__` of each entry in sys.modules outside the image's site-packages, printed once by the run). Alternatively, state that the closure was checked by reading the imports.
        (d) The completion check will fail as written. sweep0.sh's own check hard-codes 8 MSE arms (`6 if L == "ce" else 8`). With 11 MSE rates it prints FAILED ("11 of 8 arms") even when the run is complete. "All 51 values are logged" is then not verifiable by the script, which is the check the contract relies on. The count must change with the rate list.
        Not required: runq.sh and check_repro.sh do not affect any value, so their md5s are optional. The Shifter image tag is fixed inside sweep0.sh, so its md5 covers the tag. The image digest and the GPU model are not recorded; recording `nvidia-smi -L` in provenance.txt is advisable, since check_repro's exact match is GPU-sensitive.
R-H13: PASS (as planned) — "`bench/check_repro.sh` must print `REPRO OK` first". To be checked after the run.

R-S1:  PASS — No "mode", "curvature" or "best" misused in the contract.
R-S2:  FAIL (soft) — Three points:
        (i) "F1b is replaced … by a fact" conflicts with charter §9: ids are never reused, and a changed fact is superseded by a new id. The entry must be a new id (e.g. F1c), with F1b's status set to "superseded by F1c". F1's ᵇ entries at MSE 0.003, 0.1 and 0.3 should also be marked superseded by the new id; the contract mentions only F1b.
        (ii) The repeat prediction "matches F1b at printed precision (4 decimals)" does not work for MSE: F1b prints MSE at 2 decimals (and F1's 18.46 / 61.3 / 92.8 at 2–1 decimals). Each comparison should name its source and precision: the stage-0 files in $SCRATCH/hn_logs/bso_A1_sweep0/*.log (ARM lines, 4 decimals) for the 42 repeats, and F1 at its printed digits for the 3 extras. Otherwise "matched" is ambiguous at 2 decimals.
        (iii) The seed-6/7 prediction compares single runs with a mean ("all above 10.88, the 0.015 mean"). That is fine as a prediction. The fact must not restate it as "0.015 is best" without the paired comparison of the decision rule.
        Pre-existing, outside this contract: F1b's open interpretation (MSE fails abruptly and seed-dependently above ~0.02) has no task in active/ to explain it. Charter §7 requires either an explanation or an open task. The new fact should carry the interpretation, labelled open, and the knowledge lead should open the task.
R-S3:  PASS — One run of 51 arms, one queue, one worker.

Required fixes (for BLOCK), each minimal:
1. Name the analysis script that computes the seed means, paired differences, paired standard errors and seed-win counts from the 6 new .json files. Record its md5 in provenance.txt (or in a second provenance line written when it runs). Save its output to a log in $SCRATCH/hn_logs/bso_A1_sweep0b/. The fact cites that log for every derived number.
2. Before the run, commit the edited sweep0.sh (or record `git status --porcelain` in provenance.txt and stop if the tree is dirty), so that the recorded commit identifies the code that ran.
3. Extend the provenance to the full local import closure: record the md5 of every non-image module loaded at run time, or state in the contract that yardstick_seq.py, series.py and soap.py import no other local file (checked by reading them).
4. Change sweep0.sh's completion check from 8 to 11 MSE arms (better, derive the count from the rate list), so that ALLDONE certifies all 51 values.
5. Enter the result as a new fact id (not "replacing" F1b). Mark F1b, and F1's MSE 0.003 / 0.1 / 0.3 entries, "superseded by <new id>". Keep the MSE tuned rate labelled preliminary and the scope (one bench, one size, 600 steps).
Recommended (not blocking): compare the 42 repeats against the stage-0 log files at 4 decimals; add `nvidia-smi -L` to provenance.txt; run the smoke test through runq.sh; revise the wall-time estimate to about 25 min.
```
