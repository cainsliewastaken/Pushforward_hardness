# A1-T-asym. Why the root-test radius is unstable from order 24 to 32 (theory gap M2)

**Status:** **closed on the owner's decision (closed/README.md#c9)**, 2026-11-28 ("Yes, use source zeros"). R is exact from the source zeros (charter §2; `theory/THEORY.md §1` (formerly H1_removable_sources)), so its question is answered by the theory (R-H0a; calibration CAL20–CAL23). Nothing in this file is to start: no derivation, no check and no §5 run. It is kept for the record only; a reopening needs a new file in `active/` stating what is different (charter §8). Status line changed by the active admin, 2026-11-28.

~~**Status:** proposed (raised by the theory admin after A1 stage 1a, 2026-11-28; recorded by the active admin). Not audited, not approved to run. **Audited by all four admins before it runs.**~~

## Scope
The CE series of the outputs along a step, for this network (bench model, CE, published SOAP at rate 0.025, θ_150, seed 5). Derive the asymptotic form of $\|c_k\|$ and, from it, the order $K_{\rm rt}$ (and the margin $\delta$) at which $\hat\rho$ is stable to 1%. Not in scope: the edge solves themselves (A1 stage 1b), other states or seeds, MSE (A2 may reuse the result).

## Why the theory missed (`audits/a1s1a_theory_after.md`, M2)
- The prediction assumed one isolated branch point, $\|c_k\|\sim k^{-1/2}\rho^{-k}$, giving about a 0.8% drop of $\hat\rho$ from 24 to 32.
- Measured drops were 1.7–9.3% [F10, F12], which would need a prefactor exponent of about 1.2–7: not one fixed singularity type.
- The instability depends on the direction, not on the distance to the edge: pcg2 beyond the edge 0.06%, `lbmin` at the edge 9.3%, SOAP's step on $F$ far inside 6.4%.
- Candidates (hypotheses): a complex-conjugate pair of singularities (oscillating $\|c_k\|$ against the 8-wide envelope window), or near-equal competing sources (tanh1, tanh0, smx1 within a factor 1.6 [F10]).
- BEST_STEP and `theory/` give no asymptotic form for these coefficients, so this is a gap in the theory, not a weak fact.

## What would settle it
1. A derivation, submitted to `theory/inbox/` (statement, proof, hypotheses, mark), of the leading asymptotics of $\|c_k\|$ for this model class (tanh, softmax, LayerNorm sources), including when two sources or a conjugate pair compete.
2. Its check against the 12 saved norm vectors of the 1a pilot (`$SCRATCH/hn_logs/bso_A1s1a_pilot/coeffs/`, md5s in its `results.json`): it must reproduce the measured 24→32 ratios per point (0.956, 0.936, 0.907, 1.0006, 0.970, 0.983, 0.963) as a written prediction before it is compared.
3. From it, the $K_{\rm rt}$ and estimator (window, fit range) that make $\hat\rho$ stable to 1% at the 1a points, stated as a parameter (USER_RULES B2). If that order is above 32, a confirming root test at that order at the 1a points (a separate, small measurement in this task's contract).

## Compute
- Step 2: numpy on the saved norm vectors (each under 1 KB); seconds on one login node, through `bench/runq.sh`, under the owner's compute rules.
- Step 3 (only if needed): root tests at higher order at about 7 saved points. At the pilot's measured 1.4 s (order 24) and 2.1 s (order 32) per test at N = 1024, an order-48 or 64 test is estimated at a few seconds each, so minutes in total; memory to be checked in the smoke test. Re-projected in the contract.

## Depends on / blocks
- Uses: F10, F12 (preliminary); BEST_STEP Theorem 5 (root test), Theorems 3.1–3.3 (homogeneity, max over sources).
- **Blocks the A1 stage 1b contract** (its $K_{\rm rt}$, $\delta$ and edge certification; R-H7). Bears on OH6 (needs the same root test) and A2 (root test along MSE steps).
- Not a repeat: no earlier task studied the coefficient asymptotics (F2 used order 8 only).

## Audit (2026-11-28)
- **Contract v2: PASS from all four admins** (closed, theory, knowledge, active), consolidated in `audits/asym_v2_consolidated.md`, with 8 non-blocking notes for the derivation. v1 was blocked by theory and knowledge. ~~The derivation may start. The check and the conditional §5 run each need their scripts audited and the owner's yes for compute.~~
- **Superseded (2026-11-28):** the v2 PASS was an audit error (R-H0a; the case became calibration CAL20–CAL23). The task was closed on the owner's decision (closed/README.md#c9), and nothing here starts.

### Merged from inbox (active admin, 2026-11-29; files now in `active/inbox/merged/`; record only, task closed C9)
- **Contract v1** `2026-11-28_2000_worker_A1-T-asym-contract.md` (md5 17d6e6616db50739c8bd2e599480f011): closed PASS, theory BLOCK, knowledge BLOCK (`audits/asym_v1_*.md`). Not run.
- **Contract v2** `2026-11-28_2100_worker_A1-T-asym-contract-v2.md` (md5 083137d6da316f2411441da27231c14e): PASS from all four (`audits/asym_v2_consolidated.md`; later called an audit error, R-H0a, CAL20-23). Code `audits/code_audit_a1tasym.md`; derivation `theory/inbox/2026-11-28_2200_worker_A1-T-asym-derivation.md`, audited `audits/asym_derivation_theory.md`. **§3 check ran:** `$SCRATCH/hn_logs/bso_A1Tasym_check/` (commit a358ee1, A1TASYM CHECK OK; C1 3/5, C2 FAIL, C3 FAIL, C4 PASS; branch D3), scored in `audits/asym_after_theory.md` (11 held, 14 missed). §5 (order 128) never run.
- **Predictions** `2026-11-28_2200_worker_A1-T-asym-predictions.md` (md5 7a0a52be881942fafb7315f76df3bf0c, frozen at 4d7c950, md5 logged by the check): §1-§4 and the branch scored in `audits/asym_after_theory.md`; §5 not scored (not run).
- **Contract v3** `2026-11-28_2300_worker_A1-T-asym-contract-v3.md` (md5 bb92daabddbb53fb048102b1358b7e16): closed PASS, theory BLOCK, knowledge BLOCK (`audits/asym_v3_*.md`). Not run (D0, §5); closed on the owner's decision (`closed/README.md#c9`).

_Pinned contracts (paths referenced by bench/ wrappers) stay in `active/inbox/`; the others moved to `active/inbox/merged/`. See inbox/README.md. Merge triage: `$SCRATCH/hn_logs/held/active_admin/merge/G1–G4.md` (merge auditors; flags reported to the main agent)._
