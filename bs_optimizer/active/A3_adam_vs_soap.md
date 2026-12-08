# A3. Explain how Adam's and SOAP's steps relate to their line optima on CE and MSE

**Status (active admin, merge of 2026-11-29; supersedes the line below):** stage 1 done (Adam tuned AF3; equal flops AF4; contract v2 has no delta audit on file). Stage 2a (line optima) not run; A5 saved no checkpoints, so the planned reuse needs a rerun or a reword.

**Status:** proposed (opened by the knowledge admin, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained
- **Knowledge AF1:** Adam at rate 0.003 (untuned) is often short of its line optimum on CE, but not consistently on MSE.
- **Knowledge F3:** SOAP at rate 0.02 is near its line optimum mid-run on CE.

There is no explanation of the difference.

## Prerequisite
Tune Adam the way SOAP was tuned (published `torch.optim.Adam`, rate swept until the best rate is inside the range, 3 seeds, both losses). Comparisons at an untuned rate are not valid.

## Plan
To be written as a contract once the prerequisite is done.
- **The contract:** `active/inbox/2026-11-29_worker_A3-contract-v1.md`.
- **Audit, four admins:** **theory FIX** (`audits/a3_v1_theory.md`, wording F1: the identity holds for `s_line` but not for `frac`; fix pending). Closed PASS, knowledge PASS, active PASS (`audits/a3_v1_{closed,knowledge,active}.md`). **Not cleared** until F1 is applied and delta-checked (status corrected by the active admin, 2026-11-29).

## Overlap with A5 (active admin, 2026-11-29; reworded the same day after `audits/backlog_fix_active2.md` Step 3)
- A3's stage 2a measures SOAP's `s_line` and `frac` on CE at the tuned rate 0.025, seeds 5–7. A5's stage 1 (`active/inbox/2026-11-29_worker_A5-contract-v1.md`) measures the same SOAP-CE line optima at the same rate and seeds, more densely (every 10 steps) and scored on an independent set.
- **A5 supplies SOAP-CE line optima to A3.** If A5 runs first, A3's SOAP-CE arm cites A5's fact for `s_line` and `frac`. A3 still adds its own m(d) evaluations (the guaranteed segment 1/m(d)) at A5's saved checkpoints, since A5 defers m(d) to an addendum.
- **The other direction is conditional.** If A3 runs first, it supplies A5 only if it uses A5's protocol: a scoring set disjoint from the set that picks `s_line`, A5's checkpoint spacing, and A5's grid.
- A3's Adam arms, and its SOAP-MSE arm, are not affected.
- **On the cap:** A3 uses a grid top with no `edge_lin` cap. A5 will match it only once **A5 v2 removes the cap**: A5 v1 still has `top = min(64, 0.999/edge_lin)`, blocked in `audits/a5_v1_active.md`. Until then the two are not comparable on that point (`closed/SUMMARY.md` line 21).

## Added by the knowledge admin (2026-11-28)

- Adam's early MSE steps also go past the estimated edge (AF1: 1.88 at step 25, 1.56 at step 65), without an explanation.
- Once both optimizers are tuned: which of SOAP and Adam gives more accuracy per flop on each loss, and why. No end-loss record of Adam exists yet.

## Merged from inbox (active admin, 2026-11-29)
- **Contract v1**, `inbox/merged/2026-11-29_worker_A3-contract-v1.md`, md5 12f81ad0a159b9a6b9e4386f5c916a2a. Superseded. Audits: theory FIX F1 (frac identity) with P1–P6, closed/knowledge/active PASS (`audits/a3_v1_*.md`). Not run.
- **Contract v2**, `inbox/merged/2026-11-29_worker_A3-contract-v2.md`, md5 202eb6a8f280548d4573a43aa0b78721. It applies F1 and the other notes. **No delta audit on file.** Code: active PASS; knowledge NOT READY (K-C1), fixed in ac220ff, not re-audited (`audits/a3_code_*.md`). Stage 1 ran: `bso_A3_sweep_r2`, `bso_A3_ext1`, `bso_A3_eqflop_r2` (all ALLDONE, PROVENANCE UNCHANGED). Void: `bso_A3_sweep` (dirty tree) and `bso_A3_eqflop` (PROVENANCE CHANGED). Facts AF3 (rate sweep; CE 0.02, MSE 0.01 preliminary) and AF4 (equal flops: CE Adam lower by 0.0194, se 0.0028, 3/3; MSE SOAP lower by 1.0396, se 0.476, 0/3). Predictions P1 (rate), P2 (mean) and P3 (both losses) missed (AF3:37, AF4); R-H2b covered only P3 (theory/THEORY.md §10.10 item 1 (formerly ACCOUNTS (1))). **Stage 2a/2b: not run.**
- A5 v2 removed the cap and ran (F16), so lines 20–24's condition "once A5 v2 removes the cap" is met. But A5 saved no checkpoints (`bso_A5_line_r2` has only jsons and logs) and dropped m(d). So line 21's "A3 adds its own m(d) evaluations at A5's saved checkpoints" cannot be done as written.

_Pinned contracts (paths referenced by bench/ wrappers) stay in `active/inbox/`; the others moved to `active/inbox/merged/`. See inbox/README.md. Merge triage: `$SCRATCH/hn_logs/held/active_admin/merge/G1–G4.md` (merge auditors; flags reported to the main agent)._
