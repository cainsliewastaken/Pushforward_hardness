# A2. Explain SOAP's abrupt, seed-dependent failures on MSE above rate 0.02

**Status (active admin, merge of 2026-11-29; supersedes the line below):** done, branch C (mixed), preliminary (contract v3, run bso_A2_steps; v3 unaudited, no code audit of a2_steps.py); facts F14, F15. Open follow-ups never acted on: more seed-6-type seeds, order 32 vs 24 at large m, restated predictions (result lines 58–61).

**Status:** proposed (opened by the knowledge admin, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained (knowledge F1c, F2, F3; F1b is superseded by F1c, and the cells below are unchanged in F1c)
- **F1c** (~~F1b~~; corrected by the active admin, 2026-11-29): at rates 0.025–0.05, single MSE runs jump to 1.6–5.9× their loss at the next lower rate, with a pattern that depends on the seed: seed 6 is fine at 0.025 and fails at 0.03; seed 7 fails at 0.025. The A2 contract v1 (§3, a reading of the F1c logs, unaudited) finds these are long early plateaus (steps 20–100), not blow-ups.
- **F2, F3:** at rate 0.01, SOAP's early MSE steps go far past the *estimated* edge of R (`edge_lin` up to 59.6) and still lower the fresh loss.

## Why it matters
SOAP's usable rate on MSE, and so its accuracy per flop there, is set by this failure. A theory-backed account of it is what an improvement would target: BEST_STEP §3 and Theorem 8 for the edge of R; F9 for the per-direction stability.

## Plan
To be written as a contract (charter §9): which theory statement predicts where the failure starts, and the measurement that tests it. ~~One candidate measurement is the root-test radius along SOAP's actual steps around the failing steps, not only the linearised estimate.~~
- **Superseded (active admin, 2026-11-29):** the root test is not used as R (charter §2; `closed/README.md` C9), and neither is the linearised estimate (`closed/SUMMARY.md` line 21).
- **The contract:** `active/inbox/2026-11-29_worker_A2-contract-v1.md`. It computes $m(d)=\max_u r_u(d)$ from the source zeros of BEST_STEP Theorem 3 along SOAP's actual steps. Its outcomes are "inside $S=\{m<1\}\subseteq R$" (Theorem 3.2) or "outside S, membership in R undecided" (`theory/THEORY.md §1` (formerly H1_removable_sources)).
- **Audit, four admins:** **closed BLOCK, fix pending** (`audits/a2_v1_closed.md`: one reading-rule flaw, R-H0c, a one-line fix). Theory PASS (`audits/a2_v1_theory.md`), knowledge PASS (`audits/a2_v1_knowledge.md`), active PASS (`audits/a2_v1_active.md`). **Not cleared.** It runs only after the closed fix is applied and delta-checked, and after the srcR m(d) path is fixed (status corrected by the active admin, 2026-11-29).

## Merged from inbox (active admin, 2026-11-29)
- **Contract v1**, `inbox/merged/2026-11-29_worker_A2-contract-v1.md`, md5 aba548ce228c561596229610e15fa079. Superseded. Audits: closed BLOCK (R-H0c reading rule), theory PASS with P1–P7, knowledge PASS, active PASS conditional on the srcR fix (`audits/a2_v1_*.md`). Not run.
- **Contract v2**, `inbox/merged/2026-11-29_1700_worker_A2-contract-v2.md`, md5 ed15256832d8c2b7583a41c9fa1a2acf. Superseded by v3 after the charter §2 change (4df44ae). No audit. Debug only (`dbg_a2_stub1`, `dbg_a2_real1`), nothing measured kept.
- **Contract v3**, `inbox/merged/2026-11-29_worker_A2-contract-v3.md`, md5 c6ad88645b026191b82ca026b09404c6: root test K=24, srcR dropped. **No audit on file; no code audit of a2_steps.py.** Ran: `$SCRATCH/hn_logs/bso_A2_steps/` (A2_STEPS OK, PROVENANCE UNCHANGED, commit 4bec5b8), smoke `bso_A2_steps_smoke`.
- **Result**, `inbox/merged/2026-11-29_worker_A2-result.md`, md5 941781c1d32837598f7468d0146dbd55. Branch C (pairs A, C, C, B). Facts F14 (plateau reading) and F15 (root-test profile). Unaudited. Predictions: P6 got the 20% outcome; P1 (seed 6), P3, P4 and P5 missed; P2, P7 and P8 held. Restated predictions for the root test were requested (v3 §5) and never written.
- **Open, not acted on:** the result's three follow-ups (more seed-6-type seeds; order 32 against 24 at large m; restated predictions), result lines 58–61.

_Pinned contracts (paths referenced by bench/ wrappers) stay in `active/inbox/`; the others moved to `active/inbox/merged/`. See inbox/README.md. Merge triage: `$SCRATCH/hn_logs/held/active_admin/merge/G1–G4.md` (merge auditors; flags reported to the main agent)._
