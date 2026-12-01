# BESTGAIN — active admin note (active row; signer active_admin:am3, fork; did not write the contract)
RULES_AT: 1708912 HEAD: 24a18bf FRAME_DIFF: read (CHARTER appendix since 1708912 incl. per-step causes first 6c6bc7d; published-optimizer rankings not results 896bca6; theory/knowledge admins propose tasks e804811; structural changes after a pass; login-GPU runs as a class; one login node)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
AUTHOR: theory_admin:tm5 (proposer under CHARTER e804811; the theory row is a separate tm5 fork)

## R-H0p (whole contract)
- BG1 (L16) claims "better at every step" only in conditional expectation per step, citing Th 10 and §8 L191: obeys §8 (no multi-step / end-loss claim). PASS.
- BG2 (L17) is marked [exact under order 1, R dropped, kernel at θ_t, c predictable]; truncations labelled (L57). No partial sum stated as a result. PASS.
- L17 (d): a per-direction gain is flagged as an OWNER QUESTION under L23, and "Moments only; no distributional form": PASS.
- The cap is the edge of R estimated by ρ̂₃₂, labelled cap-set (L34); not a design option. PASS.
- L20 reads the run as a per-step account first ("no path effect needed"), and L22–25 order the causes target → estimator → readout → code, per 6c6bc7d. PASS.
- No bar, no ranking of published optimizers; 0.1 is a disclosed fixed gain, not a reference optimizer. PASS.
R-H0p: PASS

## R-H00 (decision value, precision, effort)
- The decision (L9) is live: D4's MSE leg is held, D6 is CE-only, DERIV S2 holds the gain target, and the coordinator wants D4's MSE leg released on the target question.
- Precision ±0.05 in g (L10) is set against the gap to explain (0.47 vs 0.225 vs 0.1). Effort is medium; cost is in proportion: Stage T is CPU under 15 min; M1 is 9 g × 8 batches × 72 F + ~64 F ≈ 5.3e3 F ≈ 8e11 flops per state, 2.4e12 for 3 states, 3–5 min on a login GPU (L42). Arithmetic checked. Cheapest first in principle (D → T → M1).
- **S-A1 (STRUCTURAL; M1's trigger is undefined; L32–34):** "M1 only if T1–T2 leave > 0.05 unexplained", but T1–T2 only move the gaincheck's proxy (0.225) and produce no measured g†. "Unexplained" has no reference number: the run's apparent g† is described only as "nearer 0.1" (L20). So the staging cannot decide whether M1 runs, and the decision (L9) needs g† to ±0.05, which only M1 measures. Minimal fix, either: (a) make M1 unconditional, since it is cheap (~3–5 min, 2.4e12 flops) and is the only readout that measures g†, with T1–T2 kept as the account of which approximation moves the proxy; or (b) state the trigger numerically, e.g. skip M1 only if T1–T2 put the corrected g*_{G̃,c} ± its SE wholly on one side of the midpoint (0.468 + 0.1)/2 by more than 0.05, so the ĝ-vs-0.1 ordering is decided without M1.
- **S-A2 (STRUCTURAL; why-question branch with no test; L4 vs L34):** the why question includes "early on CE (k=100 +0.0352 …)", but the only CE work is "one CE control state" read "at k ≥ 300" (L34, L39). Nothing answers the CE early-phase part, and km3's R13 says no early per-direction CE state is saved. Fix, either: (a) add one early CE state (k ≈ 100) to M1, naming where it comes from (a saved OH1 v4 CE state, or D4's CE replay saving one per R13); or (b) narrow the why question to MSE plus late CE, and state that the CE early-phase account stays with OHCE/T6BIAS.
R-H00: FAIL

## Row
- R-H0a–c and the Needed? block: present (L44–48); the answers are consistent with theory/ (5W §10.3, Th 3, 5) and the facts (OH1v4MSE L130–131; OHCE L195–196; the gaincheck labelled preliminary, not a fact). PASS.
- R-H5 duplication: not a repeat of D4 (D4 measures 5W on SOAP's step at one-step CE states; BESTGAIN derives g† for the design's own step and audits the gaincheck proxy), of MSEgap (its theory follow-up), or of OHCE (OHCE reads the CE outcome; BESTGAIN is the per-step account). T6BIAS: BG3 (L18) is the bias of the single-reading plug-in g*_{G̃,c} with noisy 1/λ̂ weights. T6BIAS is the windowed ppool estimator's bias against its own Th 5 target. These are different estimators, so neither should absorb the other. But BESTGAIN's cause 3 (L25, "Readout (T6BIAS covers the bias readout)") makes BESTGAIN a named reader of T6BIAS's early readout, which bears on T6BIAS's open R-H00. Recorded for the parent (WORDING W1). PASS.
- R-H6: theory cited (MEMORY_GAIN 5W, Th 3, 5, Lemma 0; DESIGN; ESTIMATORS E10–E12; BEST_STEP Th 9–10); new mathematics goes to theory/inbox at Stage D. PASS.
- R-H8: predictions numeric with probabilities (L37–39); cost in flops and wall time (L42). PASS.
- R-H10: Stage T on login05 CPU, thread-capped; M1 through runq and the gate on a login GPU under the class rule (≤ ~1 h). PASS.
- R-H13: M1 lacks a "REPRO OK in the session" precondition. WORDING W2 (it carries to the RUN-line note; it doesn't change the decision).
- R-H14: new item; no loop. PASS.
- R-S3: one derivation fork, CPU readouts, one small measurement. PASS.
ROW: BLOCK

## Findings
- STRUCTURAL S-A1: define M1's trigger numerically or make M1 unconditional (above).
- STRUCTURAL S-A2: test the CE early phase (k ≈ 100) or narrow the why question (above).
- WORDING W1: say in L25 that BESTGAIN reads T6BIAS's early readout, i.e. which per-step cause explains OHCE's k=100 result, so T6BIAS's decision has a named reader.
- WORDING W2: M1's RUN PLAN gets the check_repro (REPRO OK) precondition.
- WORDING W3: name the data that M1's diag(QᵀGQ), ν² and ς̂² are estimated on, disjoint from F (seed 31021) per E12 (b)'s independence; F 31021 is also S5COMMON's and D4's set A, so state the reuse.
- WORDING W4: M1's grid argmin has no stated error. Say the empirical g† is read as the grid point with the lowest J̄ only when it beats its neighbours at 2 SE (E12 (b)); otherwise it is an interval. This is the theory row's R-H2a to confirm.

SIGN gate=BESTGAIN role=active rule=R-H00 verdict=FAIL by=active_admin:am3 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=BESTGAIN role=active rule=ROW verdict=BLOCK by=active_admin:am3 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H00
CONSOLIDATED: PENDING (theory, closed, knowledge)
