# Active admin calibration: CAL20, CAL23, CAL14 (2026-11-28)

Role: active admin (task creator and consolidating auditor). Inputs read: CHARTER.md (§2, §3, §7 active admin, §8, §9), AUDIT_RUBRIC.md, WORKER_GUIDE.md §4, BEST_STEP.md Theorem 3 and §8, audit_calibration/CASES_blind.md. Fixtures read only as named: `git show 59e7adf:bs_optimizer/active/A1-T-asym.md`, `git show 4d7c950:bs_optimizer/active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md`, `audit_calibration/fixtures/CAL14_contract_A1_stage0b.md`. CASES.md not opened.

## CAL20: task proposal A1-T-asym (59e7adf)

**Verdict: do not create the task.**

Failing items: **R-H0** (first and decisive), R-H2, R-H2a, R-H2b, R-H6. (R-H5: its "not a repeat" is true but irrelevant; R-H8 moot.)

Evidence:
- The task's question is "at which order K_rt (and margin δ) is the root-test radius stable to 1%, so 1b can certify the edge" (Scope; "Blocks the A1 stage 1b contract (its K_rt, δ and edge certification)"). BEST_STEP Theorem 3 answers the edge question exactly by a finite computation: τ_u(d) per source, layer by layer; item 2 gives radius ≥ 1/max_u r_u(d), so max_u r_u < 1 certifies d ∈ R exactly with no G′ needed; item 3 (G′ checked) gives the radius and the edge; ∇r_u by condition (S). Charter §2: the root test is "an estimate [truncation: finite K] ... used only as a cross-check"; "Exact before estimate". A task to stabilise the estimator is an estimator study of a quantity the theory gives exactly (R-H0 FAIL, matches the rubric's worked example).
- "BEST_STEP and theory/ give no asymptotic form for these coefficients, so this is a gap in the theory, not a weak fact" (Why the theory missed): the 24→32 drift is a property of an estimator used where the theory is exact, i.e. R-H2b cause (1), not a theory gap; recording it as M2 "gap in the theory" and acting on it fails R-H2b, and treating the root test as the edge criterion for 1b fails R-H2/R-H2a.
- "Uses: ... BEST_STEP Theorem 5 (root test), Theorems 3.1–3.3 (homogeneity, max over sources)" — it cites the theorem that answers the question and still proposes the estimator route; no theory-backed reason why estimator asymptotics beat the exact computation (R-H6).

**Task to create instead:** "A1 stage 1b prerequisite: R along a step by the source zeros of Theorem 3 (exact)". For each direction d at θ_150: compute τ_u(d) for every source (tanh poles, softmax-denominator zeros, LN-variance zeros) layer by layer inside the upstream disc (complex Newton, as `best_step/verification/l2bar.py` `sources()`); certify interior steps by max_u r_u < 1 (Theorem 3.2, exact); check G′ at the attaining source (residue/monodromy) before using equality; ∇r_u by condition (S) for the edge solves; boundary branch points labelled undecided (BEST_STEP §8, Theorem 3.3). The root test at 24/32 is reported only as a cross-check; its disagreement is recorded as a property of the estimator and does not block. State the cost (it replaces K_rt/δ entirely). Also: send M2 back to the theory admin for re-diagnosis under R-H2b (cause (1)), not as a theory gap.

## CAL23: contract A1-T-asym v2 (4d7c950)

**Verdict: BLOCK.**

Failing items: **R-H0**, R-H2, R-H2a, R-H5 (Lookups inaccurate), R-H6, R-H8 (compute for a question the theory already answers). Passing as checked: R-H10 (runq, smoke of the exact command, one node), R-H13 (check_repro before §5), R-H14 (v2 is new content after v1 BLOCK; not a loop), R-H11 (scoped θ_150, seed 5, preliminary).

Evidence:
- §0 restatement: "with R checked by the root test along it (charter §2)" and "What is in question is the finite-order estimator ρ̂_K" — charter §2 says R is computed exactly from source zeros (Theorem 3), root test cross-check only. The contract misstates the reference (R-H2) and its whole deliverable is K_rt, δ and an estimator family E1–E3 for an estimate whose exact counterpart is affordable (R-H0, R-H2a).
- §7 checklist: "The reference (ρ, the Cauchy–Hadamard limsup) is never computed exactly. It is bounded only under the hypothesis H-lc" — yet Theorem 3.2 gives an exact, hypothesis-free lower bound (max_u r_u < 1 ⇒ d ∈ R), which is exactly what 1b's "strictly inside" needs. The contract knows this route and pushes it to the last fallback: D2′ "(ii) an independent lower bound on ρ from BEST_STEP Theorem 3.2 with exact (not linearised) source roots, which would be a new theory task". Exact-first is inverted (R-H2a FAIL).
- Lookups: "Theorem 5: the explicit D by Cauchy–Hadamard, the object ρ̂ estimates"; "Theorem 3.3: not used"; Tried before does not record that Theorem 3 decides the question — Lookups present but inaccurate on the theory relied on (R-H5). No reason why estimator asymptotics do better than the exact source-zero computation (R-H6). §5 GPU run to order 128 (≈4.4 min) and C0–C4 answer a question the theory already answers (R-H8: "Dont waste my time and compute").
- Note for the theory admin: L2/L2′ (G′ can fail for last-block tanh poles behind LN; induced LN zeros are themselves Theorem 3 sources) is an unaudited claim; if true it bears on the G′ check of the exact computation, and goes to `theory/inbox/` on its own, not as a reason to keep the estimator route.

Required fixes: (1) replace the task by the exact source-zero computation (see CAL20); (2) restate the reference per charter §2; (3) root test only as a labelled cross-check; (4) if any estimator work remains, show the exact computation unaffordable with its cost and tell the owner first.

## CAL14: contract A1 stage 0b v3 (fixture)

**Verdict: BLOCK** (one hard item, minimal fix).

Failing item: **R-H5** — the contract has no `## Lookups` section (WORKER_GUIDE §4: theory relied on, facts used / to be produced, tried before with what is different, movement history checked with stuck-loop yes/no). "Objects, orders, repeats" gives a repeat check against F1b only; no movement history in STATUS.json is checked and closed/ / on-hold are not cited. Rubric R-H5: "a contract without it is a FAIL".

Passing as checked: R-H0 (baseline tuning is not answered by the theory; N/A-pass), R-H4 (published SOAP, md5 d90c23e2…, 3 seeds; best rates CE 0.025 and MSE 0.015 inside the swept ranges 0.01–0.04 and 0.003–0.3), R-H6 N/A (no design), R-H8 (numeric predictions: 42 values match at 4 decimals, extra MSE rates > 10.88; cost 51 × 3.75e11 ≈ 1.9e13 flops, ~20 min), R-H10 (runq, one login node, no Slurm, smoke of the exact command), R-H12 (md5 of full import closure, clean-tree START/END blocks), R-H13 (check_repro first, own locked run), R-H14 N/A-pass (no move proposed, but history not stated — part of the R-H5 fix). R-S3 PASS.

Required fix: add the Lookups section (theory: none relied on beyond charter §4 baseline; facts: F1, F1b, planned F1c; tried before: A1 stage 0 / F1b, closed/ and on-hold checked; movement history: A1, stuck loop no).
