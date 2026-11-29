# A2. Explain SOAP's abrupt, seed-dependent failures on MSE above rate 0.02

**Status:** proposed (opened by the knowledge admin, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained (knowledge F1c, F2, F3; F1b is superseded by F1c, and the cells below are unchanged in F1c)
- **F1c** (~~F1b~~; corrected by the active admin, 2026-11-29): at rates 0.025–0.05, single MSE runs jump to 1.6–5.9× their loss at the next lower rate, with a pattern that depends on the seed: seed 6 is fine at 0.025 and fails at 0.03; seed 7 fails at 0.025. The A2 contract v1 (§3, a reading of the F1c logs, unaudited) finds these are long early plateaus (steps 20–100), not blow-ups.
- **F2, F3:** at rate 0.01, SOAP's early MSE steps go far past the *estimated* edge of R (`edge_lin` up to 59.6) and still lower the fresh loss.

## Why it matters
SOAP's usable rate on MSE, and so its accuracy per flop there, is set by this failure. A theory-backed account of it is what an improvement would target: BEST_STEP §3 and Theorem 8 for the edge of R; F9 for the per-direction stability.

## Plan
To be written as a contract (charter §9): which theory statement predicts where the failure starts, and the measurement that tests it. ~~One candidate measurement is the root-test radius along SOAP's actual steps around the failing steps, not only the linearised estimate.~~
- **Superseded (active admin, 2026-11-29):** the root test is not used as R (charter §2; `closed/README.md` C9), and neither is the linearised estimate (`closed/SUMMARY.md` line 21).
- **The contract:** `active/inbox/2026-11-29_worker_A2-contract-v1.md`. It computes $m(d)=\max_u r_u(d)$ from the source zeros of BEST_STEP Theorem 3 along SOAP's actual steps. Its outcomes are "inside $S=\{m<1\}\subseteq R$" (Theorem 3.2) or "outside S, membership in R undecided" (`theory/H1_removable_sources.md`).
- **Audit, four admins:** **closed BLOCK, fix pending** (`audits/a2_v1_closed.md`: one reading-rule flaw, R-H0c, a one-line fix). Theory PASS (`audits/a2_v1_theory.md`), knowledge PASS (`audits/a2_v1_knowledge.md`), active PASS (`audits/a2_v1_active.md`). **Not cleared.** It runs only after the closed fix is applied and delta-checked, and after the srcR m(d) path is fixed (status corrected by the active admin, 2026-11-29).
