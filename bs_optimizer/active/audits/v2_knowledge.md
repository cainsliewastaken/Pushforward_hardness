# Knowledge-admin audit: A1 stage 1, contract v2 (`calib/proj/A1_stage1_contract_v2.md`)

Auditor role: knowledge admin (charter §7). I did not write the contract. Read: CHARTER.md, AUDIT_RUBRIC.md, USER_RULES.md, knowledge/SUMMARY.md, knowledge/{soap,adam}/{FACTS,SUMMARY}.md, the contract v2, bench/sweep0b.sh, runq.sh, check_repro.sh, the imports and `main` of bench/stepgap.py, the imports of bso.py and series.py, tf_check.py `radius` and its header, STATUS.json (A1 row), active/audits/audit_active_A1s1.md (scope only). No runs, no edits besides this file.

## What knowledge/ already says on this point

- The best step $d^*$ has never been computed: soap/FACTS.md "Not yet computed (active/A1)"; soap/SUMMARY.md lists "How much of the attainable one-step decrease SOAP gets" as unexplained, covered by A1 [F8, F9].
- Nearest existing object: `lbmin` (F8), a stand-in capped by the linearised estimate of R, scored on fresh data: 107× SOAP's decrease at CE 150 (rate 0.02, one draw). F8's MSE-50 note shows the linearised cap cutting every capped direction below SOAP's decrease.
- R of SOAP's own step is known only as estimates: `edge_lin` and an order-8 batch root test `edge_rt` (F2, CE rate 0.02: 1.41/1.08 at step 5, 0.30/0.24 at step 105). The true R along SOAP's step is open (F2 "Open").
- The order-1 full GN quadratic predicts SOAP's one-step decrease within about 7% at one state (F6, no saved log).
- All of F2–F9 are seed 5, rates 0.02 (CE) / 0.01 (MSE), i.e. untuned-rate states; only F1c is 3-seed with full provenance.

## Can the task add to or improve on it

Yes. It computes the object knowledge lists as missing (R by the root test at $K_{\rm rt}=24,32$, a checked interior/edge solve, named stand-ins when no check passes), and §7 (line 61) measures $\hat\rho$ of SOAP's own step, which answers F2's open question and feeds A2. It is not a repeat of F8: the state is at the tuned rate (line 96) and R is the root-test R, not the linearised cap. Its outputs would be new fact ids; nothing in the contract proposes editing F2/F8 (they stay as stand-in/estimate facts).

## Rubric

VERDICT: BLOCK

- R-H11 Seeds and states: **PASS** — line 76: every number labelled "1 seed (5), 1 state, preliminary", submitted to knowledge/inbox/ as preliminary, no stage-3 explanation before seeds 6 and 7; scope limited to one pilot state (lines 13–15). (Note under improvements: the "Effect on stage 2" rule, lines 131–133, draws a method consequence from this one state.)
- R-H12 Traceability of facts being entered: **FAIL** — two gaps, each enough on its own:
  1. **No log path.** Lines 84–85 launch `a1s1.py` through `runq.sh` with no output file and no output directory. `runq.sh` does not capture the child's stdout (it runs `"$@" &` with no redirect; only `runq.log` gets START/END lines). `sweep0b.sh`, the stated model (line 81), writes every arm to `$OUT/*.log`/`*.json` and `provenance.txt` under `$SCRATCH/hn_logs/...`; the contract names none of this. As written, the pilot's numbers would be session output only, the exact defect of F4, F6, F7 and the F1 ᵇ cells.
  2. **The md5 list (line 81) does not cover every script the result depends on.** `stepgap.py`, which the contract reuses for `ceiling` (`lbmin`) and `cg` (starts, lines 39–40), does `from diag import soap_rot` (stepgap.py line 31); `diag.py` is not in the list. The root-test envelope fit is cited from `best_step/verification/tf_check.py` `radius` (line 29); if `rootR.py` imports or ports it, that file is a dependency, it is not in the list, and it lies outside the `bs_optimizer` tree whose cleanliness `sweep0b.sh`'s `git status --porcelain bs_optimizer` checks.
- R-H14 No stuck loops: **PASS** — STATUS.json line 10: A1 has no movement history and stays in `active/` (status "proposed"); v2 is a new contract version and no move is proposed.
- R-S1 Vocabulary: **PASS** — no "mode" except a dictionary sense ("run mode", lines 15, 125); no "curvature"; Gauss–Newton named as such.
- R-S2 Scope of claims: **FAIL (soft)** —
  - line 126, branch (b): if $d^*$ is the minimiser of $L_D$ inside R and $\hat\rho_D(d_{\rm SOAP})>1$, then $d_{\rm SOAP}$ is feasible and cannot beat $d^*$ on $L_D$; "does not beat" can only happen on $F$, which says $D$ is too small (or the solve failed), not "SOAP is near the best step". The set on which "beats" is judged (lines 125–126) is not stated.
  - line 128, branch (d): "the spread in loss over the starts says which" overstates; a loss spread can suggest, not decide, solver failure against non-existence.
  - line 64: "$L_D(\theta+d^*)$ is within 10% of the decrease of $L_F$" compares a loss with a decrease; as written the sufficiency fact would be computed from an ill-defined criterion (presumably the decrease on $D$ against the decrease on $F$).

Required fixes (for BLOCK), each minimal:
1. Name the output directory (e.g. `$SCRATCH/hn_logs/bso_A1s1_<label>/`) and state that `a1s1.py` (or a wrapper, as `sweep0b.sh`) writes the full log, a json of every reported number, and `provenance.txt` with start and end blocks there; the smoke and pilot commands redirect to it.
2. Add `diag.py` to the md5 list, and either add `best_step/verification/tf_check.py` (md5, plus its git status, since it is outside `bs_optimizer`) or state that `rootR.py` re-implements `radius` without importing it. Rule stated in the contract: the list is every local file imported at run time (as `sweep0b.sh`'s comment does).

## Improvements (not blocking)

1. **Rate and schedule of the state are not in the command.** Lines 84–85 set no rate; `stepgap.py` defaults to `YLR=0.02` (line 174), F8's untuned state, while line 96 claims tuned-rate states (CE 0.025, F1c). State the rate and the decay horizon $K$ (600, since the linear decay depends on it) in the command and record them in the log; otherwise the fact may silently be at the F8 state and mislabelled.
2. **`tf_check.py` sets `torch.set_default_dtype(torch.float64)` at import** (its line 18). Importing it would change the SOAP trajectory to $\theta_{150}$ from the float32 run that F1c and `check_repro.sh` validate. Also `radius` is numpy (line 174), so the "gradient through the envelope fit" (contract line 45) needs a torch port; state that the port is checked against `radius` on the same coefficients.
3. **Data seeds.** State the generator seeds of $D$, $D'$ and $F$, whether $D\subset D'$, and that $F$ is disjoint from both and from the SOAP training stream; record them in the provenance block. `stepgap.py` already uses 2024+seed, 999+seed and 31337.
4. **Record host, GPU type and Shifter image digest** in the provenance block, as F1c's `provenance.txt` does; the 4-decimal reproduction is GPU-specific (check_repro.sh header).
5. **Comparison with F8.** The prediction "ratio 80–200" (line 105) sits next to F8's 107, which is at rate 0.02; say that F8 is a different state and not a direct check.
6. **Stage-2 consequence (lines 131–133)** is drawn from one seed and one state; mark it provisional until seeds 6 and 7.
7. **Fact routing.** Say which outputs are SOAP facts for `knowledge/inbox/` ($\hat\rho$ of $d_{\rm SOAP}$, SOAP's fraction of $d^*$'s decrease) and which are reference/method facts for `active/inbox/` (solver checks, sufficiency of $D$), and that F2/F8 are not edited but may later be superseded by new ids.
