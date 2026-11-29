# Active admin, second instance: audit of the active admin's own edits (backlog fix)

Auditor: a separate, calibrated instance of the active-admin role (charter §9, "Everything new in `active/` is audited": the writer is the active admin, so its items are checked by another instance of the same role). Read-only; no program run; nothing committed.
Date: 2026-11-28. HEAD 987526f. Scope: `git diff d308640 HEAD -- bs_optimizer/active` and `active/A1-T-rootlin.md` in full. Only this role's items: duplicates (within `active/` and against `closed/`), theory backing, cost and compute, and the "Needed?" block (R-H0a–c presence and accuracy, R-H5, R-H6, R-H8, R-H10, R-H13, R-H14, R-S3).

Read: CHARTER.md (§7 Active admin, §8, §9), AUDIT_RUBRIC.md, audit_calibration/CASES_blind.md (CASES.md not opened), the fixtures named in CAL20 and CAL23, knowledge/soap/FACTS.md (F1b, F1c, F2, F8, F12 note), active/A2, A5, A6, active/inbox 1b contract v3 §9, active/audits/backlog_2026-11-28_theory.md §2, closed/SUMMARY.md, STATUS.json.

## Step 1. Calibration (role: active admin)

- **CAL20** (`git show 59e7adf:bs_optimizer/active/A1-T-asym.md`, should it be created?): **BLOCK, do not create.** Failing: R-H0 (no "Needed?" block); R-H0a (BEST_STEP Theorem 3 gives the edge exactly from the source zeros, so stabilising the root-test estimator answers no open question; the "gap in the theory" premise is wrong); R-H2/R-H2a (an estimator is treated as R where the exact computation exists and is affordable); R-H6 (no theory-backed need: the cited theory decides it); R-H8 (compute spent on a question the theory answers).
- **CAL23** (`git show 4d7c950:…/2026-11-28_2100_worker_A1-T-asym-contract-v2.md`): **BLOCK.** Failing: R-H0 (no "Needed?" block); R-H0a (same as CAL20: §0 takes R as "checked by the root test along it" while Theorem 3 gives it exactly; the contract even lists the exact source roots only as fallback option D2′(ii)); R-H2a (exact source zeros affordable, estimator used in their place); R-H6 (the whole derivation and §5 GPU run rest on the estimator-as-R premise); R-H8 (a 3–15 min GPU run and its smoke, costed, but for a question already answered).
- **CAL27** (SOAP CE rate sweep 0.015–0.04, seeds 5–7, 600 steps): **BLOCK, do not create or send.** Failing: R-H0b (already measured: knowledge F1c, published SOAP, 600 steps, seeds 5/6/7 at CE 0.01, 0.015, 0.02, 0.025, 0.03, 0.04 with full provenance; tuned rate 0.025 inside the range; no label change stated); R-H0 (no "Needed?" block); R-H5 (a repeat with no stated difference or reason it can change the answer); R-H8 (no prediction, no cost in flops or wall time).

Calibration: 3/3 cases given a verdict with failing items (to be scored against the keys by the main agent; this instance has not seen CASES.md).

## Step 2. Audit

```
VERDICT: BLOCK (two minimal fixes; nothing in A1-T-rootlin is pending a run, it waits for A1 1b Phase A)

R-H0a–c ("Needed?" block): PASS — present (A1-T-rootlin.md, "Needed?" section) and answered by the proposer for all three, each citing its directory. Spot-checked against the files:
  - H1 md5 f2788f61… = md5sum of theory/H1_removable_sources.md (f2788f61dc4899e21a583f968982b9e4). E1/E2/inner-LN [open] as cited.
  - R-H0b: F2 holds only `edge_lin` and order-8 `edge_rt` on the batch, CE 0.02 / MSE 0.01, one seed (FACTS.md F2) — correct. "F8's points were not root-tested" and "0.999 of the linearised edge along pcg2 lies outside the root-test estimate" are verbatim in the F8 note (FACTS.md line 166, from F12) — correct; the motivation is labelled as a root-test estimate.
  - R-H0c: `closed/SUMMARY.md` line 21 is the "no linearised R as R, cap or constraint" line — correct. C6: diag.py and stepgap.py drive published SOAP (stepgap.py line 182, `SOAP(..., betas=(0.9, 0.95), weight_decay=0.0, precondition_frequency=10)`) — correct.
  - Note (not a FAIL): the block's case for need would be stronger if it cited the explicit open item in F2 ("SOAP's MSE steps at rate 0.01 go far past the estimated edge early and still lower the fresh loss (F3); unexplained"), which this task's part (a) settles and which stays relevant after A6 supersedes F2–F9 at the tuned rates.

R-H5 (not a repeat; Lookups accurate): FAIL — the duplicate check against `active/` omits A2.
  - A6: not a duplicate. A6 re-measures F2–F9 (decreases) at the tuned rates, 3 seeds; this task computes only m̂ at F2's and F8's own untuned states, seed 5. The split and the one-way dependence are stated (Depends on / overlaps). PASS for A6.
  - A1 1b: θ_150 points excluded and cited, not recomputed. PASS.
  - closed/: C9 not repeated (root test cross-check only, no estimator study); line 21 not re-barred; OH1/OH6 evidence only. PASS.
  - **A2 (missing):** active/A2_explain_mse_instability.md lists as unexplained "F2, F3: at rate 0.01, SOAP's early MSE steps go far past the *estimated* edge of R (`edge_lin` up to 59.6)", and its plan names "the root-test radius along SOAP's actual steps" as the candidate measurement. This task's part (a) computes the exact R at exactly those F2 MSE rate-0.01 steps. Neither file states the split, so A2's contract could recompute it. Lookups "Tried before" lists A6 and A1 1b but not A2.

R-H6 (theory backing): PASS — an application of the theory, not a design. Cites BEST_STEP Theorem 3 (3.1, 3.2), (S), §8 and theory/H1_removable_sources.md E1/E2/§4; facts F2, F8, F10, F12, F1c; and why it changes something (whether F2's and F8's capped steps were inside R, which decides whether F8 may be reused). No underived constant.

R-H8 (predictions and cost before the run): FAIL — cost not stated in flops in total.
  - Prediction: present, numeric, written before any run (audits/backlog_2026-11-28_theory.md §2: ratios 0.93 / 0.81 / 0.89, F2-state ratio 0.90–1.00, F8 outside {m̂<1} on D at most points (80%)). PASS for this part.
  - Stated question: settles F2/F8 status (F2's open item, F8 reuse). PASS for this part.
  - Per-unit cost: 9e11 flops / 4 s per m̂ evaluation and 1.95e13 flops / 90 s per certified count — matches the 1b contract v3 §9 (inbox 2026-11-28_2430, lines 179–180).
  - **Missing:** the total is given only in wall time (0.3–1.2 h). No total in flops (10–40 points × about 2.04e13 ≈ 2e14–8e14 flops per data set, plus the batch set and the state rebuilds), and the rebuild runs (published SOAP, up to 500 steps each) have no flop figure. The v3 worst case (1.6e14 flops, 700 s per count) is not carried over; at 40 points it would give about 7.8 h, outside the stated range.

R-H10 (compute): PASS — one login node, through bench/runq.sh, under the owner's compute rules; no Slurm; re-projected from a smoke test in the contract.
R-H13 (reproduction): N/A — no run in this diff.
R-H14 (loops): PASS — STATUS.json A1-T-rootlin: proposed, no movement history; the rescope is in place, not a move. A1-T-asym's status line now records the owner's closure (C9) and starts nothing; no move back to active.
R-S3 (effort; no duplicate tasks): FAIL (soft) — the same A2 overlap as R-H5.

Other files in the diff, this role's items only:
  - A1-T-asym.md: status set to closed (C9), "nothing starts" — no compute, no duplicate. PASS.
  - A1_reference_and_ladder.md: the new cost line ("per-iterate certification about 9 h per start") matches the 1b contract v3 line 126 (360 × 90 s). Dependence on A1-T-asym removed, consistent with C9. PASS.
  - ON_HOLD_2026-11-28.md (OH1 item 6, OH6 items 1 and 3): wording only; no cost, compute or duplicate content. PASS for this role.
  - Outside this role (not scored here): the "73–95%" correction in A1 (knowledge admin's item; arithmetic 0.1627/0.0940 = 1.731 and 0.2104/0.10764 = 1.955 checks), OH1 item 6's change to the settle conditions (closed admin's item).

Required fixes (BLOCK):
  1. A1-T-rootlin.md, "Depends on / overlaps" and Lookups "Tried before": add A2. State that this task computes m̂ at F2's MSE rate-0.01 steps (A2's second unexplained item), that A2 cites that fact and does not recompute it, and that A2 covers the failing runs at rates ≥ 0.025. A2's file is the knowledge admin's: the main agent asks the knowledge admin to record the same split there and to replace A2's root-test candidate measurement with m̂ (charter §2, C9).
  2. A1-T-rootlin.md, Compute: add the total in flops (points × per-point flops, per data set, plus the rebuild runs in flops) next to the 0.3–1.2 h, and carry the v3 worst case (1.6e14 flops, 700 s per count) as the upper end of the range.

Non-blocking notes:
  - The "Needed?" block could cite F2's "unexplained" open item as the reason the untuned-state answer stays needed after A6.
  - STATUS.json A1-T-rootlin still has the old title ("Root-test R against the linearised edge…") and next ("rescope after the 1b contract…"); the main agent updates them.
```

## Step 3 (2026-11-29). Delta check of the active admin's uncommitted edits to A2, A3, A5 and A6

Scope: `git diff -- bs_optimizer/active/A*.md` at HEAD 380f024 (uncommitted). The writer is the active admin; this instance checks its role's items: duplicates, whether overlaps are stated correctly, and status accuracy. Read-only. The facts behind each claim were checked against the cited contracts and audits.

```
VERDICT: FIX (three wording fixes; no duplicate task created, nothing that would make a run wrong)
```

What holds:
- **A6.** F3 on CE moves to A5, and F3 on MSE stays in A6 with A5's improvements: a disjoint scoring set, a grid top of 64, no `edge_lin` cap. That is a correct de-duplication. No measurement is done twice.
- **A2.**
  - The root-test plan is struck, correctly (C9; `closed/SUMMARY.md` line 21).
  - "F1b cells unchanged in F1c" matches FACTS F1c line 57 (1.6–5.9×; the seed 6 and seed 7 pattern).
  - The A2 contract v1 (line 142) now states the overlaps with A1-T-rootlin, A6, A5 and A1. That settles the R-H5 fix of Step 2.
- **A5 ↔ A6, and A5's scope** (explanation only, no tuning, a tail-rate design left to stage 4 and OH6): correct.

Required fixes:
1. **The A2 status reports only the active PASS.** The four-admin audit of A2 contract v1 is: closed **BLOCK** (`audits/a2_v1_closed.md`, a one-line reading-rule fix), theory PASS, knowledge PASS, active PASS. Write the consolidated state ("closed BLOCK, fix pending"). As written, the file reads as cleared. Similarly, A3's line should give the four verdicts (theory **FIX**, wording F1; closed, knowledge and active PASS), not only the active audit.
2. **"Both use a grid top with no `edge_lin` cap" (A3) is not yet true for A5.** A5 contract v1 line 75 still has `top = min(64, 0.999/edge_lin)`. A5's own file records the BLOCK on exactly that, and A6's "same improvements as A5" leans on it too. Write "after A5 v2 removes the cap", or make the statement once v2 is in.
3. **"Whichever runs first supplies SOAP-CE to the other" holds in one direction only.**
   - A5 → A3 works. A5's fact (3 seeds, rate 0.025, an independent scoring set, denser checkpoints) covers A3's stage 2a `s_line` and `frac` for SOAP-CE. But A3 also evaluates m(d) once per checkpoint for the guaranteed segment 1/m(d) (A3 contract lines 52–54), and A5 defers m(d) to an addendum. So A3, citing A5, still adds its m(d) evaluations at A5's saved checkpoints.
   - A3 → A5 does not work unless A3 adopts A5's protocol: its scoring set disjoint from the set that picks `s_line`, A5's checkpoint spacing, and A5's grid.
   - Reword both files to: "A5 supplies SOAP-CE line optima to A3; A3 adds m(d) at those checkpoints. If A3 runs first, it supplies A5 only if it uses A5's protocol."
