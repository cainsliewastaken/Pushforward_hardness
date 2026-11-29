# A2. Explain SOAP's abrupt, seed-dependent failures on MSE above rate 0.02

**Status:** proposed (opened by the knowledge auditor, calibration 2026-11-28). Not audited, not approved to run.

## What is unexplained (knowledge F1b, F2, F3)
- **F1b:** at rates 0.025–0.05, single MSE runs jump to 1.6–5.9× their loss at the next lower rate, with a pattern that depends on the seed: seed 6 is fine at 0.025 and fails at 0.03; seed 7 fails at 0.025.
- **F2, F3:** at rate 0.01, SOAP's early MSE steps go far past the *estimated* edge of R (`edge_lin` up to 59.6) and still lower the fresh loss.

## Why it matters
SOAP's usable rate on MSE, and so its accuracy per flop there, is set by this failure. A theory-backed account of it is what an improvement would target: BEST_STEP §3 and Theorem 8 for the edge of R; F9 for the per-direction stability.

## Plan
To be written as a contract (charter §9): which theory statement predicts where the failure starts, and the measurement that tests it. One candidate measurement is the root-test radius along SOAP's actual steps around the failing steps, not only the linearised estimate.
