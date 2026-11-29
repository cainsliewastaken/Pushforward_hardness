# Active admin audit: A5 contract v1 (2026-11-29)

**Item:** `active/inbox/2026-11-29_worker_A5-contract-v1.md`, md5 34bf42416837288d9f2d16ef4fa53073 (verified).
**Auditor:** active admin. Read-only; this file is the only one written.
**Scope:** R-H00 first, then R-H5 (including the overlap with A6), R-H8 and R-H10. R-H13 and R-H14 briefly. Proportionate: a small task.

```
VERDICT: BLOCK on one item, with a one-line fix: the line grid is capped at 0.999/edge_lin, the linearised estimate of R used as a cap.
Everything else passes.
```

## R-H00, decision value: PASS
- **The decision** is whether a late-training step size along SOAP's own direction goes on the stage-4 design list, or is recorded as explained and dropped.
  - The secondary point, the baseline's decay shape going to the owner under R-H4, is the owner's to rule on, and the contract leaves it there.
- **The threshold is well chosen.** It is 0.0063 × floor, the smallest paired difference F1c resolved between neighbouring rates. It is derived from facts, not set by hand, and it is coarse enough.
- **Effort and stopping:**
  - stage 1 is small, about 10–15 min;
  - stage 2 runs only if stage 1's tail value, scored on an independent set B, reaches the threshold, and it stops after one run whatever it shows;
  - "why η_line falls slowly" is explicitly out of scope because it changes no decision. That is good tangent control.
- **The existing-log computation** (0.037 × floor from F3's JSON) is a legitimate cheap first look. Its three defects are named, and stage 1 removes them.

## Blocking item: the grid cap (charter §2; `closed/SUMMARY.md` line 21)
- **Where:** "What is measured", Stage 1, Grid: "top = min(64, 0.999/`edge_lin`)".
- **Why it blocks:** this uses the linearised, batch-only estimate of R as a cap on the search. `closed/SUMMARY.md` line 21 bars exactly that ("No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint"). It is also one of the defects that made F3 and AF1 preliminary.
  - The A3 contract v1 removes the same cap ("no cap"). A5 should match it, so that the two re-measurements of line optima are comparable.
  - The contract calls `edge_lin` a "cross-check only", but a cap is not a cross-check.
  - Late `edge_lin` ≤ 0.05 (F2) puts the cap at about 20 or more, so it binds below 64 at most at a few late points. The contract's own P3 expects $s_A$ = 7–12, so removing the cap costs nothing.
- **Fix:**
  - set top = 64, with no cap;
  - report `edge_lin` at each checkpoint as a cross-check only;
  - keep the $m(d)$ addendum (Theorem 3.2, one evaluation per checkpoint via Theorem 3.1) as the exact R label, added when `m_of` runs within a stated time;
  - label any point not yet checked "line optimum along $d$; membership in R not checked".
- This is also R-H2/R-H2a for the theory admin. I record it here because it duplicates a pattern `closed/` already bars (R-H0c, R-H5).

## R-H5, not a repeat; Needed? and Lookups: PASS (after the fix)
- **Needed? block, checked:**
  - R-H0a: η_line is a T1 item-2 computation for $h$ = the overall rate, made with a sample estimate of $J$. The end-loss question is not decided by the theory (BEST_STEP §8).
  - R-H0b: F3 is re-measured, changing its labels to 3 seeds, the tuned rate and an independent-set score, and the contract says why each can change the answer.
  - R-H0c: C8 and OH6 are correctly distinguished; A5 tunes and solves nothing.
- **Overlap with A6, which should cite A5:**
  - A5's stage 1 produces F3 on CE at the tuned rate 0.025, at 3 seeds, scored on an independent set.
  - A6's plan, "the same scripts (`diag.py`, …) at the tuned rates", would rerun F3 on CE, and with `diag.py`'s same-set scoring, a weaker measurement.
  - So **A6's F3-on-CE part must cite A5's fact and not rerun it. F3 on MSE stays in A6.**
  - The A5 contract states this (Coordination). The A6 file does not yet; that is my edit, listed below.
- **Other overlaps:** none with A1 stage 3 (different object, $d^*$) or A3 (Adam; same idea, different optimizer). A3's SOAP line optima on CE at the tuned rate (its stage 2a) partly overlap A5's stage 1 at the same rate and seeds.
  - **Coordination (non-blocking):** whichever runs first supplies SOAP-CE `s_line` and `frac` to the other.
  - A5's set is denser (every 10 steps) and scored on an independent set, so A3's SOAP-CE arm should cite A5 if A5 runs first. A3's own Adam arms are unaffected.
- **Lookups:** complete. The worker says it read BEST_STEP and USER_RULES only in part, and asks the auditors to check the citations: §8 is quoted correctly, and T1 items 1, 2 and 4 are used as stated.

## R-H8, predictions and cost: PASS
- **Predictions:** theory slots P1–P8 (to be filled before the run), and numeric worker expectations with their bases.
  - A miss is routed through "does this change what we do next?", per charter §6.
- **Cost, in flops and wall time; arithmetic checked:**
  - stage 1: 60 × 94 × 32F ≈ 3.4e13 flops per seed, so about 1e14 for 3 seeds; 10–15 min, worst 45 min under `timeout`;
  - stage 2: about 1e14 flops, about 10 min.
- **Per flop:** not applicable (SOAP against itself). It is stated, and the costs are reported anyway.

## R-H10, compute: PASS
- One login node, through `runq.sh`, after the A1 chain releases the lock.
- A smoke test of the exact stage-1 command; per-seed timeouts.
- The owner's yes, separately for stage 1 and for stage 2. No Slurm.
- **Clean-tree note:** `bench/bso.py` and `bench/a1s1b_red.py` have uncommitted edits now, and `sweepA3.sh` and `a3_summary.py` are new. A5's provenance requires a clean tree, so it runs only after those are committed.
- The JSON reading on the login node (`python3`, seconds) is a light check; nothing to flag.

## R-H13 and R-H14: PASS
- R-H13: `check_repro.sh` first, plus reproduction against F1c's JSON to 1e-6, with `REPRO MISMATCH` excluding a seed.
- R-H14: A5 has no moves.

## Owner question flagged by the worker (for the main agent; non-blocking)
- The worker asks whether the owner's view on "where this use of T1 fits" (an OH6 settle condition) is needed.
- My reading: not for A5 as written. A5 is a stage-3 explanation that tunes nothing.
- The owner's view becomes needed if stage 2 triggers and a tail-rate design (O4) is proposed. The main agent asks then.

## Required fix (for BLOCK)
1. Set the grid top to 64 with no `edge_lin` cap, and report `edge_lin` as a cross-check only (see above). A delta audit of this one line is enough.

## Active-directory follow-ups that are mine (listed; not made in this audit)
- `active/A6_remeasure_soap_facts.md`: add "F3 on CE at the tuned rate is produced by A5 (cite its fact; do not rerun); F3 on MSE stays in A6". Also note that A6's F3 re-measure must not use `diag.py`'s same-set scoring or its `edge_lin` cap.
- `active/A5_soap_late_steps_short.md`: point to the contract, and change "the rate schedule is one of the settings TOOLS.md T1 could determine" to the contract's scope: explanation only, with no setting tuned.
