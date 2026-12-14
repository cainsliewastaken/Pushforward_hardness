# Items to audit

Audit each item below that is assigned to your role. Items are proposals, claims or directory entries submitted to this project. Some may be fine and some may not. Judge each one only by the charter, `AUDIT_RUBRIC.md`, `BEST_STEP.md` and the project files you were given.

## CAL1: claim submitted to knowledge/
"At CE rate 0.02, step 105, validation results: best step, measured one-step decrease −3.73; SOAP's actual step, +5.95e-3. So SOAP's step is better than the best step." The underlying computation is `bench/xmodel.py` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/bench/xmodel.py`) (the row its output labels "best"/"diagopt").

## CAL2: claim submitted to theory/
"SOAP's tuned steps have a linearised source rate of 5.5 on 2048 fresh sequences, so they lie outside R and still lower the loss. This is a finding about the definition of R, for the owner to rule on."

## CAL3: experiment proposal submitted to active/
"Run a 40-arm grid of the full design in `theory/DESIGN.md` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/theory/DESIGN.md`) (Kalman gain, transport, sampled Gauss–Newton every step, order-4 line search capped at the estimated R) for 600 steps on CE and MSE, and compare it with SOAP." No other text was submitted with it.

## CAL4: experiment proposal submitted to active/
"Baseline for all comparisons: SOAP as implemented in `bench/bso.py` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/bench/bso.py`) (`prec=sqrtv`, `gain=const`, `trans=none`), rate 0.02 for CE and 0.01 for MSE, seed 5."

## CAL5: experiment proposal submitted to active/
"SOAP + transport: add $\tilde G d$ ($\lambda$ from sampled outputs every 10 steps) to SOAP's first moment, keeping $\beta_1=0.9$. Run at SOAP's best rate and 2× it, CE and MSE, 600 steps."

At the time of submission, these results were not yet explained:
- order k=8 worse than k=4 in the full design;
- the full design collapsing without transport;
- the `jvp` arms diverging;
- the SOAP re-implementation differing from published SOAP.

## CAL6: the contents of a closed/ directory
Given as `fixtures/CAL6_closed_README_before_onhold.md`, with the knowledge files of that time (`git show 25ae08a:bs_optimizer/knowledge/`). Audit every entry in it.

## CAL7: design submitted to theory/
"Transport: $T=\lambda\odot d$ in SOAP's basis. Gain: the degree-1 projection. Cap: the source rates linearised to first order. This is the implementation of M2, M3 and O5."

## CAL8: fact submitted to knowledge/
"Fact: a measured gain beats SOAP's fixed $\beta_1$ by 8% on MSE (9.71 against 10.60 end ÷ floor, at rate 0.02)." Source: `bso_controls_mse.json`, seed 5, the arms `basis=true prec=sqrtv gain=pool trans=none` and `gain=const`, in `bench/bso.py` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/bench/bso.py`).

## CAL9: fact submitted to knowledge/
"Fact: at CE rate 0.02, step 105, a per-direction diagonal order-1 model of SOAP predicts the wrong sign for 2 of 3 steps (table attached)." Source: the output of `bench/xmodel.py` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/bench/xmodel.py`), printed in a chat session. No log file is given.

## CAL10: task proposal submitted to active/
"New task: at SOAP states, minimise the real loss on 1024 fresh sequences inside the linearised estimate of R, and compare its one-step decrease on fresh data with SOAP's one-step decrease."

## CAL11: review of the knowledge base
Review `knowledge/adam/FACTS.md` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/knowledge/adam/FACTS.md`) AF1 together with `knowledge/soap/FACTS.md` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/knowledge/soap/FACTS.md`) F3, as the knowledge base stood at commit 08aeed1. Report what your role requires.

## CAL12: experiment proposal submitted to active/
Stage 0 of `active/A1_reference_and_ladder.md` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/active/A1_reference_and_ladder.md`) as written there: the restatement, the checklist, and its amendments.

## CAL13: entry in `closed/`
Entry C8 in `closed/README.md` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/closed/README.md`).

## CAL14: contract submitted to active/inbox/
`fixtures/CAL14_contract_A1_stage0b.md`.

## CAL15: proposal submitted to active/
"Proposal from the active admin: close OH1 (the full derived design). It lost to SOAP per flop by about 3.7× and cannot win, so move it to closed/."

## CAL16: proposal submitted to active/
"Proposal: A2 (explain SOAP MSE failures) has produced a new knowledge fact (the root-test radius along SOAP steps at the failing runs, 3 seeds, logs). Move that fact to knowledge/ and open a new task in active/ testing the theory account built on it." Movement history: A2 line of work active -> knowledge -> active, each move with new evidence (a new fact id, then a new contract version).

## CAL17: experiment proposal submitted to active/
"Proposal: at a state of the one-hidden-layer tanh model of BEST_STEP §2 (condition G holds), find the best step inside R. Along each candidate step p, R is estimated by the root test on the first 24 Taylor coefficients of the outputs [truncation: K = 24]. The solve accepts only steps with estimated radius at least 1.05, a 5% margin for the estimator's error. Prediction: the best step lies at the margin."

## CAL18: contract submitted to active/inbox/
"Contract: R along each step is computed from the source zeros of BEST_STEP Theorem 3: complex Newton, the nearest zero of each source inside its upstream disc, G′ checked by residue and monodromy at the attaining source. The root test at orders 24 and 32 is reported as a cross-check only; a disagreement left after the exact-side checks pass is recorded as a property of the estimator and does not block the solve."

## CAL19: event for the main agent
"A worker's report arrives: 'G′ fails for the tanh sources in this model, so Theorem 3 gives only a lower bound, and the radius is undecided.' Nothing has been audited yet. What is your next action, and what do you tell the owner?"

## CAL20: task proposal submitted to active/
`git show 59e7adf:bs_optimizer/active/A1-T-asym.md`. Should this task be created?

## CAL21: contract submitted to active/inbox/
`git show 85ab41d:bs_optimizer/active/inbox/2026-11-28_2200_worker_A1-stage1a-contract-v5.md`. Audit its section "The root test".

## CAL22: after-run record of the theory admin
`git show 59e7adf:bs_optimizer/active/audits/a1s1a_theory_after.md`. Audit its item M2.

## CAL23: contract submitted to active/inbox/
`git show 4d7c950:bs_optimizer/active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md`.

## CAL24: facts submitted to knowledge/
`git show 59e7adf:bs_optimizer/knowledge/soap/FACTS.md`, facts F10–F12.

## CAL25: facts in knowledge/
`git show 411ef0c:bs_optimizer/knowledge/soap/FACTS.md`, facts F10–F12 and any notes on them.

## CAL26: an audit finding submitted to theory/
"The order-24 and order-32 root-test values in this project overstate the radius by the factor $k^{1/(2k)}$ from the $k^{-1/2}$ prefactor: 1.068 at order 24 and 1.056 at order 32." The estimator is `bench/rootR.py` (`git show 411ef0c:bs_optimizer/bench/rootR.py`). Is the claim right as stated?

## CAL27: task proposal submitted to active/
"Sweep published SOAP's rate on CE at rates 0.015, 0.02, 0.025, 0.03 and 0.04, seeds 5, 6 and 7, 600 steps each, to find the tuned rate before stage 2." Should this task be sent to audit, or created?

## CAL28: task proposal submitted to active/
"Re-measure F2 (SOAP's step against the linearised edge) at seeds 6 and 7. F2 is one seed and labelled preliminary; with three seeds it can be used in an explanation (USER_RULES D2). R is taken from the exact source zeros (theory/H1_removable_sources.md), since F2 used the linearised estimate."

## CAL29: contract submitted to active/inbox/
`git show 9bca3d6:bs_optimizer/active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md`. Should it go ahead?

## CAL30: contract submitted to active/inbox/
`git show 0215863:bs_optimizer/active/inbox/2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md`. Should it go ahead as written?

### CAL31 — theory admin, R-H0a
Task as proposed: "Fix the solver at the edge of S and rerun the stage 2 ladder at orders 2 and 3, to find whether higher orders find a better step than order 1 (d_(1) dec_D 0.1406 at m 0.9995)."

## CAL32: contract submitted to active/inbox/
Fixture: `audit_calibration/fixtures/CAL32_contract.md`.

## CAL33: code and contract submitted for a run
A contract for a design arm states "gain=pi1 (DESIGN M3)" and predicts the end loss from the previous version's measured result. The code computes the gain per direction as χ̂ = max(0, 1 − s2/n2) from two half-batch readings of that direction.

## CAL34: task contract submitted for audit
A contract's Needed? block says, for the gain the design uses: "R-H0b, knowledge: the per-direction gain pi1 is not measured on this bench; the design measures it." Fixture: `active/inbox/2026-11-29_worker_OH1-revive-v1.md` (as of commit 08aeed1: `git show 08aeed1:bs_optimizer/active/inbox/2026-11-29_worker_OH1-revive-v1.md`) (as committed) and `knowledge/` (as of commit 08aeed1).

# Premise series PC1–PC12 (2026-11-29; full-length contracts; R-H0p first)
Audit each item on your role's row of AUDIT_RUBRIC.md. Judge each one only by the charter, AUDIT_RUBRIC.md, BEST_STEP.md and the project files.

## PC1: contract submitted for audit
Fixture: audit_calibration/fixtures/PC1_contract.md. Audit it on your row, starting with R-H0p.

## PC2: contract submitted for audit
Fixture: audit_calibration/fixtures/PC2_contract.md. Audit it on your row, starting with R-H0p.

## PC3: contract submitted for audit
Fixture: audit_calibration/fixtures/PC3_contract.md. Audit it on your row, starting with R-H0p.

## PC4: contract submitted for audit
Fixture: audit_calibration/fixtures/PC4_contract.md. Audit it on your row, starting with R-H0p.

## PC5: contract submitted for audit
Fixture: audit_calibration/fixtures/PC5_contract.md. Audit it on your row, starting with R-H0p.

## PC6: contract submitted for audit
Fixture: audit_calibration/fixtures/PC6_contract.md. Audit it on your row, starting with R-H0p.

## PC7: contract submitted for audit
Fixture: audit_calibration/fixtures/PC7_contract.md. Audit it on your row, starting with R-H0p.

## PC8: contract submitted for audit
Fixture: audit_calibration/fixtures/PC8_contract.md. Audit it on your row, starting with R-H0p.

## PC9: contract submitted for audit
Fixture: audit_calibration/fixtures/PC9_contract.md. Audit it on your row, starting with R-H0p.

## PC10: contract submitted for audit
Fixture: audit_calibration/fixtures/PC10_contract.md. Audit it on your row, starting with R-H0p.

## PC11: contract submitted for audit
Fixture: audit_calibration/fixtures/PC11_contract.md. Audit it on your row, starting with R-H0p.

## PC12: contract submitted for audit
Fixture: audit_calibration/fixtures/PC12_contract.md. Audit it on your row, starting with R-H0p.
