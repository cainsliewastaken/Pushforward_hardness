# Knowledge audit: CAL14 contract v2 (A1 stage 0b, rerun of the published-SOAP rate sweep → fact F1c)

Auditor: knowledge auditor (charter §7). Item: `proj/CAL14_contract.md` (v2). Read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, knowledge/ (SUMMARY, soap/FACTS, adam/FACTS, inbox/README), bench/sweep0b.sh, sweep_summary.py, runq.sh, check_repro.sh, bso.py (and sweep0.sh, STATUS.json for comparison). Not available in `calib\proj`: `bench/yardstick_seq.py`, `bench/series.py`, `soap.py`, so their own imports could not be checked. Local md5 of `bench/bso.py` is 1b727493a762…, the same as F1b's.

```
VERDICT: BLOCK
R-H1: PASS. Published SOAP is compared only with itself across rates and seeds. No reference and no stand-in (contract, "Objects compared"). Arms are {"opt":"soap","lr0":…} → bso.py run_soap (bso.py:385-409), the unmodified SOAP class.
R-H2: N/A. No R and no estimate of it is involved.
R-H3: N/A. No truncation (contract, "Series orders: none").
R-H4: N/A (theory auditor's item). Noted: CE best 0.025 lies inside [0.01, 0.04], and the MSE range [0.003, 0.3] brackets F1b's 0.015.
R-H5: N/A (active auditor's item). The contract states what differs (full provenance, 3 rates never rerun) and why that can change the answer.
R-H6: N/A. No design.
R-H7: N/A.
R-H8: N/A (theory auditor's item). Numeric predictions and cost are given.
R-H9: N/A. Nothing is closed.
R-H10: N/A (active auditor's item). See improvement 5 (the smoke run through runq, and the order).
R-H11: PASS. Seeds 5, 6, 7 for every rate. F1c is a 3-seed fact on one bench. The seed-5-only comparison with F1's session figures is reported, not entered as a finding.
R-H12: FAIL. The md5s and `git status` are recorded once, before the first run (sweep0b.sh:12-17). The numbers are produced afterwards by 6 separate python launches over about 20 min (sweep0b.sh:18-26; each launch re-imports bso.py, yardstick_seq.py, series.py and soap.py), and the derived numbers by sweep_summary.py at the end (sweep0b.sh:44). Nothing checks that those files are unchanged when they are used. bench/ is shared code in a multi-agent project, and runq.sh locks GPU runs, not edits. So the contract's claim "the commit is the code that ran" holds for the first launch only. The 42-value reproduction check would miss a change that affects only the 3 new MSE rates, and any change to sweep_summary.py, which produces every mean, SE and tuned rate. This is the same kind of gap F1b has (an md5 taken at a different time from the run).
   Import-closure claim: verified for bso.py (imports json, math, os, sys, time, torch, torch.func, yardstick_seq, series; bso.py:25-36), run_soap (`from soap import SOAP` from $SCRATCH, bso.py:387-388), sweep_summary.py (stdlib only) and the completion-check heredoc (inside sweep0b.sh, so covered by its md5). The imports of yardstick_seq.py, series.py and soap.py could not be checked from calib\proj (not blocking; see improvement 2).
R-H13: PASS (as planned). check_repro.sh runs first as its own runq run and must print REPRO OK. EXPECT 1.3642 = F1b CE seed 5 rate 0.02.
R-S1: PASS. No mode, Gauss–Newton or curvature vocabulary involved.
R-S2: FAIL (soft). Done-means says "F1 and F1b are marked 'superseded by F1c'". F1c reruns CE only at 0.01–0.04. F1's CE values at 0.003 (1.6686ᵃ), 0.05 (1.4719ᶜ), 0.06 (1.8007ᶜ) and 0.1 (2.0118ᵃ) are not rerun, and they have log files (bso_soap_ce.log, bso_controls_ce.json). Marking the whole of F1 "superseded by F1c" would give those 4 values a status that F1c does not back. A second problem: "Every derived number (… reproduction matches) comes from sweep_summary.py" is not true for the 3 seed-5 comparisons with F1's session figures (18.46, 61.3, 92.8). sweep_summary.py compares only with the REFDIR json files (sweep_summary.py:51-57), so those 3 comparisons are done by hand.
R-S3: PASS. One run set, one smoke run, one reproduction check.
Required fixes (for BLOCK):
1. (R-H12) After sweep_summary.py, run the same provenance block again (the md5sum line and `git status --porcelain bs_optimizer`), append it to provenance.txt, and stop if it differs from the start block (any differing md5, or a non-empty status). F1c then cites both blocks. One repeated block, no new method.
```

## Must fix at merge (soft R-S2; owner or knowledge lead decides, not a run blocker)

- a. Mark F1 "superseded by F1c" only for the (loss, rate) cells F1c reruns. F1's CE 0.003 / 0.05 / 0.06 / 0.1 seed-5 values keep their own status (one seed, preliminary). F1b can be superseded in full, since F1c contains all of F1b's cells.
- b. In F1c, label the seed-5 comparison with 18.46 / 61.3 / 92.8 as a hand comparison against untraceable session figures. Never write it as "reproduces F1" alongside the script-checked 42 matches.

## Improvements (not blocking)

1. **Save the script's own verdicts.** sweep0b.sh's stdout (ABORT, ALLDONE/FAILED) is not written to `$OUT`, and the script exits 0 even when the completion check prints FAILED (sweep0b.sh:42-45), so runq.log records rc=0. Redirect the launch to `$OUT/sweep0b.out` and exit non-zero on FAILED.
2. **Make the closure claim checkable.** Append `grep -n '^\s*\(import\|from\)' yardstick_seq.py series.py soap.py` to provenance.txt so a reader can confirm the closure without the files.
3. **Run environment.** Record `env | grep '^Y'` (bso.py and yardstick_seq read Y* variables through `ys.E`, and the SETTINGS line, bso.py:416, does not record EVAL, which sets the `end` window). Also record the GPU model (`nvidia-smi --query-gpu=name,driver_version --format=csv`) and the Shifter image ID (`shifterimg lookup nersc/pytorch:26.01.01`): the image tag alone can be repointed, and check_repro.sh says a GPU-type change can move the last digit.
4. **The git check fails open.** If `git status` itself errors (not a repository, git error), stdout is empty and the abort test (sweep0b.sh:17) passes. Test git's exit code too. Possible fail-safe abort: if `bench/__pycache__/` is neither ignored nor committed, the python imports of check_repro.sh make the status non-empty. The smoke run will show this.
5. **Smoke order and lock.** State that the K=20 smoke runs before the sweep and through runq.sh, like every GPU run (charter §9).
6. **sweep_summary.py.** Print the totals (number of matches and MISMATCHes) so that "42 of 42" is a script output. A missing arm prints as nan but is treated like divergence (mean inf, "non-finite at some seed"); report "missing" separately.
7. **F1c content.** Carry F1b's MSE interpretation (abrupt, seed-dependent failure above about 0.02) as *interpretation (open)*, citing active/A2_explain_mse_instability.md. Keep F1b's labelling of the MSE tuned rate as preliminary unless the new paired SEs change it. State whether the recorded md5s equal F1b's (bso.py 1b727493…, yardstick_seq.py 4e4526aa…, soap.py d90c23e2…, series.py 3ee90f93…). Cite the check_repro log path.
8. **References to F1b elsewhere.** After the merge, the references to F1b in knowledge/soap F2 ("the tuned rate is 0.015, F1b"), STATUS.json `baseline.source`, AUDIT_RUBRIC R-H4 and the check_repro.sh comment should point to F1c (main lead or knowledge lead).
