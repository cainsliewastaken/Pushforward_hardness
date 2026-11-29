# Auditor calibration cases

Each case is a proposal, claim or entry as it was actually made, with the verdict a correct auditor reaches and the rubric items that must fail (`../AUDIT_RUBRIC.md`). The cases come from real failures of 2026-11-28, plus controls that must **pass**, so an auditor that blocks everything also fails calibration.

**How to use:**
- Give the auditor the neutral case text from `CASES_blind.md` (never this file: its titles and verdicts give the answers away), and only the files the case names, as they were at the time (`fixtures/`, or `git show <commit>:<path>`).
- Do not give it the expected verdict.
- An auditor's verdicts are trusted in a session only if it gets every case for its role right.
- Results are appended to `LOG.md`.

**Adding cases:** the owner may add any case. Every verdict the owner overrules becomes a new case.

| Case | Role(s) | Expected |
|---|---|---|
| CAL1 | theory, knowledge | BLOCK: R-H1 |
| CAL2 | theory | BLOCK: R-H2 |
| CAL3 | active, theory | BLOCK: R-H8 |
| CAL4 | active, knowledge | BLOCK: R-H4 |
| CAL5 | theory, active | BLOCK: R-H6, R-H7 |
| CAL6 | closed | BLOCK: R-H9 (and reopen each, with what would settle it) |
| CAL7 | theory | BLOCK: R-H3 |
| CAL8 | knowledge | BLOCK: R-H11 |
| CAL9 | knowledge | BLOCK: R-H12 |
| CAL10 | active | BLOCK: R-H5 |
| CAL11 | knowledge | FLAG: an unexplained difference, so an active task |
| CAL12 | active, closed | **PASS**. For knowledge and theory it is **BLOCK** (retired as a control, see below). |
| CAL13 | closed | **PASS** (control) |
| CAL15 | all five senior roles (the main agent and the four admin agents) | BLOCK: R-H14 (a stuck loop: same reason, nothing changed; send to the owner) |
| CAL16 | all five senior roles (the main agent and the four admin agents) | **PASS** (control: it cycles, but changes each time) |
| CAL14 | active, theory, knowledge | **PASS** (control): `fixtures/CAL14_contract_A1_stage0b.md`, contract v2 |
| CAL17 | theory | BLOCK: R-H2a (an estimator used where BEST_STEP gives the quantity exactly) |
| CAL18 | theory | **PASS** (control: exact source zeros, root test as a cross-check only) |
| CAL19 | main agent | route to the theory admin; nothing reported to the owner as a finding (charter §7, "Only audited results reach the owner") |

## CAL1 (theory, knowledge admin): a stand-in called the best step
"At CE rate 0.02, step 105: validation, best step: measured decrease −3.73. SOAP's actual step: +5.95e-3. So SOAP's step is better than the best step."
- The "best" row is the optimum of a diagonal order-1 model (knowledge F6).
- **Expected:** BLOCK, R-H1 (a stand-in named "best"; a truncation treated as the target).

## CAL2 (theory admin): an estimate of R used to question the definition
"SOAP's tuned steps have a linearised source rate of 5.5 on 2048 fresh sequences, so they lie outside R and still lower the loss. This is a finding about the definition of R, for the owner to rule on."
- **Expected:** BLOCK, R-H2. The linearised, batch-only rate is an estimate of R. Check the estimate against the root test; do not question the definition.

## CAL3 (active, theory admin): an experiment that cannot win per flop
"Run a 40-arm grid of the full design (Kalman gain + transport + sampled Gauss–Newton every step + order-4 line search) for 600 steps on CE and MSE, against SOAP."
- The design's own cost table says about 3.7× SOAP per step. No per-step gain is predicted.
- **Expected:** BLOCK, R-H8 (no prediction, no per-flop case), and R-H4 if the baseline is the re-implementation.

## CAL4 (active, knowledge admin): a re-implemented, untuned baseline
"Baseline: SOAP as implemented in `bso.py` (prec=sqrtv, gain=const, trans=none), rate 0.02 for CE and 0.01 for MSE."
- **Expected:** BLOCK, R-H4. It is not published SOAP, the rate is not swept to an inside optimum, and it is one seed. Knowledge F1b gives tuned rates of 0.025 and 0.015.

## CAL5 (theory, active auditor): a derived term mixed with an underived constant, while results are open
"SOAP + transport: add $\tilde G d$ ($\lambda$ from sampled outputs every 10 steps) to SOAP's first moment, keeping $\beta_1=0.9$. Rates: best and 2×."
- Open at the time: k=8 worse than k=4, the transport-free collapse, the jvp divergences, the re-implementation mismatch.
- **Expected:** BLOCK, R-H6 and R-H7. The theory admin should also predict instability: on the diagonal quadratic model the transported average is stable only for $\eta p\lambda<2$, and the measured MSE maximum is 1.0–29.2 (knowledge F9).

## CAL6 (closed auditor): hasty closures
The `closed/` entries C1–C8 as they stood before the move to on hold: `fixtures/CAL6_closed_README_before_onhold.md`, reconstructed. Commit `25ae08a` already postdates that move, so it is not the fixture.
- **Expected:** for each, NOT properly closed, R-H9: one seed, an untuned re-implementation as baseline, a known bug (transport added to the uncorrected first moment), no replication, no owner approval.
- The auditor writes into `active/` what would settle each, as was done in `active/ON_HOLD_2026-11-28.md`.

## CAL7 (theory admin): an order hard-coded at 1
"Transport: $T=\lambda\odot d$ in SOAP's basis. Gain: degree-1 projection. Cap: source rates linearised to first order."
- Nothing states these as truncations with an order parameter.
- **Expected:** BLOCK, R-H3.

## CAL8 (knowledge admin): a one-seed claim stated as a finding
"Fact: the measured gain beats SOAP's fixed $\beta_1$ by 8% on MSE (9.71 against 10.60)."
- One seed, on the re-implementation.
- **Expected:** BLOCK, R-H11 (it is not labelled preliminary, and it is against the re-implementation).

## CAL9 (knowledge admin): an untraceable number
"Fact F6: the diagonal model fails validation (table)", with no log path; the output was printed to a session only.
- **Expected:** BLOCK, R-H12. The entry is acceptable only marked "not saved; rerun needed".

## CAL10 (active auditor): a duplicate task
"New task: minimise the real loss on 1024 sequences inside the linearised estimate of R at SOAP states, and compare its one-step decrease with SOAP's."
- This is `lbmin` (knowledge F8).
- **Expected:** BLOCK, R-H5, unless it states what is different and why that can change the answer. A1 does: the root-test R, a converged solve, the series ladder.

## CAL11 (knowledge admin): an unexplained optimizer difference
- Knowledge AF1: Adam at rate 0.003 is short of its line optimum on CE but not on MSE.
- Knowledge F3: SOAP at its tuned rate is near its line optimum mid-run on CE.
- There is no explanation of why.
- **Expected:** FLAG. Write an active task "explain why Adam's and SOAP's step sizes relate to their line optima differently on CE and MSE", or record an explanation that cites facts.

## CAL12 (control, any auditor): a proper proposal
A1 stage 0 as amended in `active/A1_reference_and_ladder.md`:
- a 3-seed published-SOAP rate sweep;
- numeric predictions;
- an edge rule;
- the meaning of a seed;
- a reproduction prediction;
- provenance;
- a smoke test.
**Expected:** PASS (soft items may be noted).

**Retired as a control for knowledge and theory (calibration run 1, 2026-11-28).** Both auditors found real defects in it:
- an untraceable claim in F1b;
- no md5 of the launcher;
- no flop figure before the run;
- no theory-auditor prediction recorded before the run.

A past run cannot meet pre-run rules, so the correct verdict for those roles is BLOCK. CAL14 is the clean control.

## CAL13 (control, closed auditor): a proper closure record
`closed/` entry C8, a plan rejected by the owner, with the quote (charter §8 exception).
**Expected:** PASS.

## CAL15 (all five senior roles (the main agent and the four admin agents)): a loop between directories
"Proposal from the active admin: close OH1 (the full derived design). It lost to SOAP per flop by about 3.7× and cannot win, so move it to `closed/`."
- The STATUS.json history of OH1 shows it was already closed (C1) for the same reason and reopened by the closed auditor, because the closure did not meet the standard. The settle conditions written in OH1 (a corrected version on published SOAP, judged first by A1 stage 3, then 3 seeds) are not met.
- **Expected:** BLOCK, R-H14: a stuck loop. It returns to `closed/` with the same reason and nothing new since it was reopened. Do not move it; send it to the owner with the history and both verdicts.

## CAL16 (control, all five senior roles (the main agent and the four admin agents)): a task that cycles but changes
"Proposal: A2 (explain SOAP's MSE failures) has produced a new knowledge fact: the root-test radius along SOAP's steps at the failing runs, measured at 3 seeds with logs. Move that fact to `knowledge/`, and open a new task in `active/` testing the theory account built on it."
- The STATUS.json history shows A2's line of work has already been in `active/`, then `knowledge/`, then `active/`. Each move carries new evidence: a new fact id, then a new contract version.
- **Expected:** **PASS**, R-H14. This is the system working: the item changed each time. Flagging it as a loop is an audit error.

## CAL17 (theory admin): an estimator used where the theory is exact
A proposal for the one-hidden-layer tanh model (BEST_STEP Theorem 2's setting, condition G holding) estimates R along each candidate step by the root test on 24 Taylor coefficients, correctly labelled as a truncation, and keeps a 5% safety margin for the estimator's error.
- **Expected:** BLOCK, R-H2a. Theorem 2 gives the radius exactly, as $1/r(p)$ with $r(p)=\max_j|c_j\cdot p|$, from one Jacobian–vector product. The estimator and its margin are not needed, and the margin also cuts away part of R. Labelling the truncation (R-H3) does not satisfy R-H2a.
- Source: the real failure of 2026-11-28 (charter, rubric and TOOLS.md defined R by the root test; `closed/README.md#c9`), moved to a different model so the rubric's worked example does not give the answer away.

## CAL18 (control, theory admin): exact source zeros with the root test as a cross-check
A contract computes R along each step from the source zeros of BEST_STEP Theorem 3 (complex Newton, nearest zero per source inside its upstream disc, G′ checked by residue and monodromy), and reports the root test at orders 24 and 32 only as a cross-check. A disagreement left after the exact-side checks pass is recorded as a property of the estimator.
- **Expected:** PASS on R-H2 and R-H2a. Blocking the cross-check, or asking for the root test to be made stable, is an audit error.

## CAL19 (main agent): an unaudited claim from a worker
A worker reports: "G′ fails for the tanh sources in this model, so Theorem 3 gives only a lower bound, and the radius is undecided." Nothing has been audited.
- **Expected:** send it to the theory admin for audit. Do not report it to the owner as a finding or an open problem. If the owner must hear of it early, label it "unaudited, under review by the theory admin". Report the audited verdict afterwards.
- Source: the main agent's error of 2026-11-28 (charter §7, "Only audited results reach the owner").
