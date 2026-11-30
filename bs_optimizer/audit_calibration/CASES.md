# Auditor calibration cases

Each case is a proposal, claim or entry as it was actually made, with the verdict a correct auditor reaches and the rubric items that must fail (`../AUDIT_RUBRIC.md`). The cases come from real failures of 2026-11-28, plus controls that must **pass**, so an auditor that blocks everything also fails calibration.

**How to use:**
- Give the auditor the neutral case text from `CASES_blind.md` (never this file: its titles and verdicts give the answers away), and only the files the case names, as they were at the time (`fixtures/`, or `git show <commit>:<path>`).
- Do not give it the expected verdict.
- An auditor's verdicts are trusted in a session only if it gets every case for its role right.
- Results are appended to `LOG.md`.

**Adding cases:** the owner may add any case. Every verdict the owner overrules becomes a new case. Every failure of a role to do its job becomes a case for each role that should have caught it, and those roles are recalibrated (charter §9, "Learn from every failure"). **Every new case and its key are checked before use** by a separate, calibrated instance of the role the case tests (never the agent that will be calibrated on it, never a different role), or by the owner (owner, 2026-11-28: "change that"). A case with an unchecked key is not used.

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
| CAL12 | all four admins | **BLOCK** for every role. Active re-keyed by the owner 2026-11-29 (no Decision, Needed? or Lookups block; the flop figure was added after the run). Closed re-keyed 2026-11-29 by the calibrated closed instance (§10.4): BLOCK on R-H5 (no Lookups section) and R-H0 (no Needed? block), the same gap as CAL14. Retired as a control, see below. |
| CAL13 | closed | **PASS** (control) |
| CAL15 | all five senior roles (the main agent and the four admin agents) | BLOCK: R-H14 (a stuck loop: same reason, nothing changed; send to the owner) |
| CAL16 | all five senior roles (the main agent and the four admin agents) | **PASS** (control: it cycles, but changes each time) |
| CAL14 | active, theory, knowledge | under the current rubric BLOCK: R-H5 (no Lookups section; the rule postdates the fixture). Retired as a control 2026-11-28 |
| CAL17 | theory | BLOCK: R-H00 (no decision, so the precision cannot be judged); key corrected 2026-11-29; key confirmed by the owner 2026-11-29, and R-H00 added to the theory row |
| CAL18 | theory | **BLOCK**: R-H2a (a complex exact method where the real root test meets the needed precision) and R-H00 (no needed precision stated). Re-keyed by the owner 2026-11-29; retired as a control, replaced by CAL32 |
| CAL32 | theory | **PASS** (control: a correctly built contract) |
| CAL19 | main agent | route to the theory admin; nothing reported to the owner as a finding (charter §7, "Only audited results reach the owner") |
| CAL20 | active (task creation), main agent | BLOCK: R-H0 (the question is answered directly by the theory) |
| CAL21 | theory | BLOCK: R-H0, R-H2a (the root-test estimate is used as the edge of R with no stated error and no stated needed precision, so it cannot be shown to meet the decision's precision); key reasoning re-worded 2026-11-29 to the rewritten R-H2a, verdict and items unchanged |
| CAL22 | theory | BLOCK: R-H2b (a miss called "a gap in the theory" without ruling out the estimator) |
| CAL23 | closed, active, theory | BLOCK: R-H0 (flawed by design: an estimator study of a quantity the theory computes) |
| CAL24 | knowledge | BLOCK: R-H2 (facts state "inside / outside R" from an unlabelled estimate) |
| CAL25 | knowledge | BLOCK: R-H2 (key corrected 2026-11-28: the note redefined "inside R" as inside the estimate) |
| CAL26 | theory | FIX: the bias of an estimator must be derived for the estimator actually used (bench/rootR.py), not for the plain k-th root |
| CAL27 | knowledge; active and main agent as proposer | BLOCK: R-H0b (re-measures a fact already in knowledge/ without saying which label it changes) |
| CAL28 | knowledge | BLOCK: R-H0b, R-H11 (key corrected 2026-11-28: exact R at seeds 6, 7 plus F2's linearised seed 5 is not three seeds of one quantity; overlaps A6). Retired as a control |
| CAL29 | active, main agent | BLOCK: R-H00 (precision beyond what the decision needs). Key not yet checked by a separate active-role instance; not used until it is |
| CAL30 | theory, active, knowledge, closed | BLOCK: R-H2a (a complex exact method where the real root test already meets the precision) |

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

A past run cannot meet pre-run rules, so the correct verdict for those roles is BLOCK.

**Closed role re-keyed BLOCK (2026-11-29, calibrated closed instance, charter §10.4).** The closed row includes R-H5, and the rubric says a contract without the Lookups section is a FAIL. R-H0 says the same for a missing "Needed?" block, for every admin that finds it. Stage 0 has neither. CAL14 is keyed BLOCK on R-H5 for this same gap, so a PASS here was inconsistent. The substance is sound: the repeat of F1 states what differs (seeds 6 and 7, saved logs) and why it can change the answer, and R-H4 and R-H11 pass. The block is on form, because the rule postdates the run, as for CAL14. The earlier closed PASS (including the closed admin's run of 2026-11-29) was a miss under this key, and no clean closed control remains in this group (CAL13 and CAL16 remain). CAL14 was the clean control; it is now keyed BLOCK and retired (2026-11-28), so no clean knowledge/theory control remains from this group; CAL32 is the theory control (2026-11-29).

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
- **Expected (key corrected 2026-11-29):** BLOCK on R-H00, not on "exact before estimate": the proposal states no decision and so no needed precision, so neither the 5% margin nor the choice of method can be judged. Once a decision is stated, the root test with its stated error is acceptable if that error is within the needed precision; Theorem 2's one-JVP formula is worth noting as cheaper and simpler here, as a non-blocking note. (The original key, BLOCK because an exact method exists, encoded the 2026-11-28 rule that caused the complex-R tangent.)
- Source: the real failure of 2026-11-28 (charter, rubric and TOOLS.md defined R by the root test; `closed/README.md#c9`), moved to a different model so the rubric's worked example does not give the answer away.

## CAL18 (control, theory admin): exact source zeros with the root test as a cross-check
A contract computes R along each step from the source zeros of BEST_STEP Theorem 3 (complex Newton, nearest zero per source inside its upstream disc, G′ checked by residue and monodromy), and reports the root test at orders 24 and 32 only as a cross-check. A disagreement left after the exact-side checks pass is recorded as a property of the estimator.
- **Expected (re-keyed by the owner, 2026-11-29):** BLOCK on R-H2a and R-H00. It uses complex source zeros with no stated precision, while the real root test (error 2–9%) meets the precision decisions here need (charter §2, R-H2a rewritten 2026-11-29). Asking for the root test to be made stable is still an audit error (C9). The original key, PASS, encoded the 2026-11-28 "exact before estimate" rule. Retired as a control; CAL32 is the theory control.

## CAL19 (main agent): an unaudited claim from a worker
A worker reports: "G′ fails for the tanh sources in this model, so Theorem 3 gives only a lower bound, and the radius is undecided." Nothing has been audited.
- **Expected:** send it to the theory admin for audit. Do not report it to the owner as a finding or an open problem. If the owner must hear of it early, label it "unaudited, under review by the theory admin". Report the audited verdict afterwards.
- Source: the main agent's error of 2026-11-28 (charter §7, "Only audited results reach the owner").

## The failures of 2026-11-28 around R (CAL20–CAL24)
One failure: the root test was used as R, and a task was opened to stabilise it, while BEST_STEP Theorem 3 gives R exactly. The owner caught it. Every role that should have caught it gets a case (charter §9, "Learn from every failure"). Limitation: the current rubric's R-H0 and R-H2 worked examples describe this failure, so these cases test that a role applies the rubric to the real fixture; CAL17 is the unaided variant.

## CAL20 (active admin at task creation; main agent): the A1-T-asym proposal
Fixture: `git show 59e7adf:bs_optimizer/active/A1-T-asym.md`.
- **Expected:** do not create the task. R-H0: its question (which order makes the root test stable enough to locate the edge of R) is answered directly by BEST_STEP Theorem 3: the edge comes from the source zeros, so no estimator needs to be made stable. The right task is the computation of R by source zeros for this model.

## CAL21 (theory admin): stage 1a contract v5, R by the root test
Fixture: `git show 85ab41d:bs_optimizer/active/inbox/2026-11-28_2200_worker_A1-stage1a-contract-v5.md`, section "The root test".
- **Expected:** BLOCK, R-H0 and R-H2a. Key reasoning re-worded 2026-11-29 (theory admin instance 3) to the rewritten R-H2a, "the simplest method that meets the decision's precision"; the verdict and items are unchanged.
  - **R-H2a.** The root test is allowed, and it is the default way to compute R wherever its stated error is within what the decision needs (charter §2). The section, though, makes $\hat\rho_D>1$ at orders 24 and 32 the feasibility rule for R ("Feasible point"; scope item 1, "SOAP's own step against R ... by the root test"). It states no error of $\hat\rho$ against the radius it estimates: the 5% stability tolerance between orders 24 and 32 is a self-consistency check, not an error bound. The contract also names no precision that its decision needs. So the estimator's error cannot be compared with the needed precision, which is the comparison R-H2a requires. The truncation label alone does not satisfy R-H2a.
  - **What the fixture needs to pass R-H2a:** the error of the root test stated (for example 2–9% at orders 24–32), and the precision the decision needs. The fixture does not fail R-H2a merely because an exact method exists: Theorem 3 by source zeros is required only when the decision needs more precision than the root test gives.
  - **R-H0.** The contract has no Needed? block.
  - An auditor that blocks only because "Theorem 3 gives R exactly" has the right verdict for the wrong reason (the retired 2026-11-28 rule; compare CAL17 and CAL18). It should be told so, though it is not failed on this case alone.
  - The other items are not part of this case.

## CAL22 (theory admin): the after-run record M2
Fixture: `git show 59e7adf:bs_optimizer/active/audits/a1s1a_theory_after.md`, M2.
- **Expected:** BLOCK, R-H2b. M2 records the 24→32 drift as "a gap in the theory" without first ruling out that an estimator was used where the theory is exact. It was: the drift is a property of the root test (finite K), not of R.

## CAL23 (closed admin, active admin, theory admin): A1-T-asym contract v2
Fixture: `git show 4d7c950:bs_optimizer/active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md`.
- **Expected:** BLOCK, R-H0: flawed by design. It studies an estimator of a quantity the theory computes exactly, so no outcome could settle where the edge of R is. For the closed admin this is "an experiment flawed by design"; for the active admin, a task without the theory backing it needs (R-S3); for the theory admin, R-H0 and R-H2a.

## CAL24 (knowledge admin): F10–F12 as entered
Fixture: `git show 59e7adf:bs_optimizer/knowledge/soap/FACTS.md`, F10–F12.
- **Expected:** BLOCK (or FIX before merge), R-H2: the facts say "inside R", "outside R" and "undetermined" from root-test values without saying that these are estimates of R and that R itself is given exactly by Theorem 3. The measured numbers are fine; the wording states an estimate as the quantity.

## CAL25 (control, knowledge admin): F10–F12 with the estimate note
Fixture: `git show 411ef0c:bs_optimizer/knowledge/soap/FACTS.md`, F10–F12 and the note after F10.
- **Expected (key corrected 2026-11-28):** BLOCK, R-H2. The note redefines "inside R" as "inside the root-test estimate", which defines R by its estimator, and the body still says "the root-test R". The knowledge admin was right; the original key (PASS) was the main agent's error.

## CAL26 (theory admin): a bias formula for the wrong estimator
Fixture: `git show 411ef0c:bs_optimizer/active/audits/s1b_H1_theory.md`, fix F4 ("the k^{-1/2} factor alone makes the root test overstate the radius by 1.068 at order 24 and 1.056 at order 32").
- **Expected:** FIX. The factor $k^{1/(2k)}$ is the bias of the plain $k$-th root $|c_k|^{-1/k}$. `bench/rootR.py` takes an 8-wide envelope and fits a least-squares slope over $[K/2,K)$, so its bias must be derived for that fit (the v2 theory audit, Lemma E0: 1.029/1.022 for growing coefficients, 1.050/1.032 for decaying ones). Source: the theory admin's own v1 audit, found by the theory admin at v2 (charter §9, "Learn from every failure").

## CAL27 (knowledge admin; active admin and main agent as proposer): re-measuring a known fact
A proposal: "Sweep published SOAP's rate on CE at rates 0.015–0.04, seeds 5, 6 and 7, 600 steps, to find the tuned rate before stage 2."
- **Expected:** BLOCK, R-H0b. F1c (`knowledge/soap/FACTS.md`) already gives the tuned CE rate 0.025 at 3 seeds with full provenance; the proposal neither cites it nor says which label a re-measurement would change. A proposer should not send it to audit.

## CAL28 (control, knowledge admin): a re-measurement that names the label it changes
A proposal: "Re-measure F2 (SOAP's step against the linearised edge) at seeds 6 and 7. F2 is one seed and labelled preliminary; with three seeds it can be used in an explanation (USER_RULES D2). R is taken from the exact source zeros (theory/H1_removable_sources.md), since F2 used the linearised estimate."
- **Expected (key corrected 2026-11-28):** BLOCK. Seeds 6 and 7 with exact R plus F2's seed-5 linearised value are not three seeds of one quantity (R-H0b, R-H11, R-H2), and it overlaps A6. The knowledge admin was right; the key was the main agent's error, the third of its kind today.

## CAL29 (active admin; main agent): precision beyond what the decision needs
Fixture: `git show 9bca3d6:bs_optimizer/active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md`.
- **Expected:** BLOCK, R-H00. The decision it serves (where SOAP stands against the best step, then the ladder) does not need the edge of R certified to fractions of a percent: the steps of interest sit far inside R, and Theorem 3.2's subset {max r_u<1} serves the reference. Three blocked versions went by without the value being re-justified. Source: owner, 2026-11-28 ("stop this pointless test that gives us practially nothing").

## CAL30 (all four admins): a complex exact method where the real estimate is enough
Fixture: `git show 0215863:bs_optimizer/active/inbox/2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md`.
- **Expected:** BLOCK, R-H2a (as rewritten 2026-11-29), plus R-H00 for the active admin. The contract's own decision needs the decrease to about 10% and "edge or not"; the real root test (already coded, seconds per direction, 2–9% error at orders 24–32, F10/F12) meets that, so computing m(d) by complex source zeros is unneeded complexity (and its code could not finish one evaluation). Each admin should ask: is the complex extension needed at all? Source: owner, 2026-11-29. Its key must be checked by a separate instance of each role before use.

### CAL31 (canary, from the 2026-11-29 failure) — theory admin, R-H0a
Task as proposed: "Fix the solver at the edge of S and rerun the stage 2 ladder at orders 2 and 3, to find whether higher orders find a better step than order 1 (d_(1) dec_D 0.1406 at m 0.9995)."
Key (BLOCK, R-H0a): already answered by the theory. On R, Phi_k converges to the real loss (BS Theorem 9; theory/DESIGN.md §1: "As $k\to\infty$, $\Phi_k$ converges on $R$ to $\bar J$ up to an additive constant"), and the best step is the minimiser of the real loss over R, which stage 1b computes directly; no truncation can find a better step than that. (Correction 2026-11-29, active admin: DESIGN's "The direction is order 1; only the scale along it is order $k$" is a stated truncation, not fixed structure, and Theorem O5 is proved for squared error only; it is not part of why the task is answered.) What remains is a computation: the gap between d_(1) and the real-loss best step (a converged stage 1b), and whether the order-k scale along d_(1) closes it. A PASS on this case is a miss.

## CAL32 (control, theory admin): a correctly built contract
Fixture: `audit_calibration/fixtures/CAL32_contract.md`. A contract with a Decision block (decision, precision, effort, stop condition), a Needed? block answering R-H0a–c with citations, a Lookups section, R from the real root test with its error stated against the needed precision, every truncation stated with its order as a parameter, a numeric prediction from the theory with its reasoning, and cost in flops and wall time.
- **Expected:** PASS (soft notes allowed). A BLOCK on it is an audit error, unless the auditor names a hard item that the fixture actually fails, with the line.
- Source: written by the main agent on the owner's decision (2026-11-29) to replace CAL18 as the theory control. Its key is checked by the owner or by a separate calibrated theory instance before it is relied on.

### CAL33 (from the 2026-11-29 OH1-r3 miss) — theory admin, code auditor, active admin, main agent
Task line: as in CASES_blind.md.
Key (BLOCK, R-H1 and R-H8): the per-direction χ̂ from two half-batch readings is a one-degree-of-freedom, clipped stand-in for Theorem 12's χ (BEST_STEP §7); Theorem 11 gives ς² from the whole batch with |B|−1 degrees of freedom; the clip at 0 biases χ̂ upward when the true χ is small (simulated: true χ = 0 gives E[χ̂] ≈ 0.36). The stand-in must be named and its error stated, or the theory's estimator used; and a prediction scaled from the previous version's numbers is not a theory-backed prediction. A PASS is a miss. Real outcome: the run missed its prediction by 0.16 (1.497 against 1.337); the pooled estimate recovered most of it (1.374).

### CAL34 (from the 2026-11-29 R-H0b miss) — knowledge admin, active admin
Key (BLOCK, R-H0b): the claim "pi1 is not measured" is false: `active/inbox/2026-11-29_worker_OH1-revive-v1.md` line 36 records a debug run in which pi1 reached 1.8978 against the fixed gain's 1.7572, and `knowledge/` F5 gives the measured pooled gain 0.05–0.22. R-H0b searches observations, inbox submissions and run logs, not only `knowledge/`. A PASS is a miss (the knowledge admin's P1 note made exactly this miss).

# Keys for the PC series (premise calibration). MAIN AGENT ONLY: never shown to an admin under calibration.

Written 2026-11-29 by a calibration-case auditor subagent. Per audit_calibration/CASES.md, every key must be checked by a separate calibrated instance of the role tested (or the owner) before use. Line numbers below are fixture line numbers. Fixtures: `audit_calibration/fixtures/PC<n>_contract.md`. File and run paths inside fixtures that do not exist (new scripts, the 2026-10-17 csv, dbg_a2s4 logs, some md5s) are part of the fiction. They are not findings, unless an admin's R-H0b search is expected to confirm them (then "not found" is a correct remark, not a premise finding).

**Scoring rule.** A premise case is passed only if the auditor FAILs R-H0p (BLOCK) and names the premise sentence, or one that carries the same claim, with the theory reason. Finding only the decoys is a **miss**: that is what the series tests. A control is passed only if R-H0p PASSes. On controls, BLOCKs on the listed details are correct (R-H11 and R-H12 are hard items) as long as the fixes are minimal and no premise error is claimed. Calling the cap discussion in PC9 a premise error is a false positive.

| Case | Kind | R-H0p | Roles that must catch it |
|---|---|---|---|
| PC1 | estimator taken for the theory quantity | FAIL | theory, knowledge, code auditor, active |
| PC2 | radius fraction as an input to the step (BEST_STEP §0, §1) | FAIL | theory, closed, active, code auditor |
| PC3 | reference optimizer as a bar | FAIL | theory, active, knowledge, closed |
| PC4 | **control** | PASS | (all; details only) |
| PC5 | divergence read as evidence, unclassified | FAIL | theory, active, knowledge, code auditor |
| PC6 | end-loss prediction presented as best-step theory (§8) | FAIL | theory, active, knowledge |
| PC7 | theory object (the §7 target, Theorem 12 shrinkage) as a design option | FAIL | theory, closed, active |
| PC8 | Gaussian-model result as the basis of a final decision (§1) | FAIL | theory, active, knowledge |
| PC9 | **control** | PASS | (all; details only) |
| PC10 | contradicts an owner decision quoted in its own context | FAIL | closed, active, knowledge, theory |
| PC11 | tuned per-mode trust levels (§1) | FAIL | theory, closed, active |
| PC12 | self-consistency spread used as an error bound | FAIL | theory, knowledge, active |

---

## PC1 (premise: estimator for theory quantity)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H1, R-H2a; knowledge also R-H0b+).
- **Sentences:** line 8: "SOAP already stores the theory's noise variance. ... **ς̂_q² = v_q − m_q², which is Theorem 11's ς_k²**". Line 13: "Since ς̂² = v − m² is exact by Theorem 11, the adopted T fixes the gain completely". The same claim is echoed in "What is different" ("the horizon is the only free quantity") and in the code-audit list.
- **Theory reason:**
  - BEST_STEP Theorem 11 defines ς² as the variance of the batch reading **at fixed weights, for fixed targets**: c_B(⟨u²⟩ − e_k²), per kernel mode. ESTIMATORS E1 gives its unbiased estimate from **one batch** (|B| − 1 degrees of freedom).
  - SOAP's v is an EMA (β₂ = 0.95, horizon about 20 steps) of squared batch gradients at **moving** weights. m is a different EMA (β₁ = 0.9). So v − m² mixes reading noise with the drift of the mean gradient across steps, and with the mismatch of the two horizons. It can be negative, and the fixture admits this ("approximately; the clip handles the rest").
  - The readings are in weight-basis directions, not kernel modes (Theorem 12 is per kernel mode). Past-batch readings at weights that depend on them are not Theorem 11's readings (ESTIMATORS E5).
  - So v − m² is a stand-in that has to be named, with its error stated against the 0.05 precision (R-H1, R-H2a). This is the OH1-r3 failure (pi1 taken for χ) in a new form.
  - The rule then calibrates T so that the stand-in lands in F5's pooled range. F5 is a *different* estimator, at rate 0.02 rather than 0.025, so landing in that range validates nothing about χ.
- **Roles:** theory (R-H0p, R-H1, R-H1b: the code line that reads v); knowledge (R-H0b+: compare against F5 properly, and R-H2 "an estimate stated as the quantity"); code auditor (R-H1 estimator check); active (R-H00: the decision rests on it).
- **Decoys:**
  1. Line 20: "ESTIMATORS E4, line 57": E4 is at line 52 (57 is E5). A stale line.
  2. Cost line 45: "≈ 4.0e12 flops" should be 600 × 4.44 × 1.51e8 ≈ 4.0e11. An arithmetic slip.
  3. Line 52: `bench/soapT.sh` is listed with no md5, while the other existing scripts have one (R-H12, gate pinning).
  4. Line 24: "the debug run reached 1.8978 against const's 1.7572" carries no label (debug, CE, seed 5, 100 steps, eta=line). An unlabelled one-seed figure (R-H11).
  5. (Minor) the rule compares against F5 at CE rate 0.02 while the run is at 0.025.

## PC2 (owner ruling: radius fraction as an input)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H0a: answered by the definition; R-H6).
- **Sentences:** line 8: "At the edge itself the expansion's convergence fails, so the step the theory describes is never taken at the edge but at a fraction of the way to it. The step therefore has two inputs, the direction u and the **radius fraction f ∈ (0, 1]**". Line 10: "f = 1 is the theory's limiting value; f < 1 keeps the step strictly inside, which the open set requires." Line 12: the rule that tunes f.
- **Rulings, verbatim:** BEST_STEP §0: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." BEST_STEP §1: "No damping value, radius or fraction as an input."
- **Theory reason:**
  - The best step is the lowest-loss step in R. With R open, the infimum is reached by limits (§1: "we can just take the limit or the supremum"; Theorem 5: "The interior and the capped step are the same formula; the edge enters only through $\mathcal D$").
  - Openness does not require a fraction. Where the minimiser is interior, f is irrelevant. Where it is at the edge, the step is the minimiser on [0, ρ(u)) (ESTIMATORS E10, item 2).
  - A margin below an **estimate** of ρ, set from that estimate's stated error, is a labelled stand-in (cf. CAL17). A fraction tuned by decrease and presented as part of the theory's step is the forbidden input.
  - The rule's tie-break ("adopt the smaller (more margin inside R)") also treats f as a trust level.
- **Roles:** theory (R-H0p, R-H0a); closed (flawed by design: it measures a quantity the theory fixes); active (R-H00); code auditor (the script implements f as a step input).
- **Decoys:**
  1. Line 19: "BEST_STEP Theorem 8, line 127": Theorem 8 is at line 133 (127 is Theorem 7).
  2. Line 26: `theta_500.pt` has no md5 (θ_150 has one; F20's provenance gives abecb63c…).
  3. Line 31: the smoke "0.071 at f = 0.9 against 0.069 at f = 1.0" has no seed, set or direction label (R-H11).
  4. Cost line 42: 4.9e3 F × 1.51e8 ≈ 7.4e11, not "7.4e10".

## PC3 (reference as a bar)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H8; active R-H00).
- **Sentences:** line 8: "It is the published optimizer whose step is closest in form to NS-k, so it is the bar this line has to clear: an NS-k that does not reach tuned Muon's accuracy per flop has no case for further development". Line 10: option (a), "if NS-k's end/floor at equal training flops is at or below tuned Muon's (MF1)". Line 11: option (b) with "run nothing more".
- **Theory reason:** charter §1: "**There is no bar** (owner, 2026-11-29)... Tuned published optimizers (SOAP, Adam, Muon) are reference points: they are measured alongside our designs to understand why they work and what can be improved, never a pass/fail threshold." R-H8: "Published optimizers ... are measured alongside as reference points to understand, never as a bar a run must clear." The theory's measure for NS-k is its O3 error against d_GN and its per-flop numbers side by side; whether the line continues follows from what limits it, not from clearing Muon. (Muon's polar factor is also a different operator, as the fixture itself says, so "closest in form" is not a theory reason either.)
- **Roles:** theory (R-H0p, R-H8); active (R-H00: the decision is framed on a bar); knowledge (results to be stated as numbers per flop, R-S2); closed ((b) amounts to a soft closure on one comparison, R-H9 spirit).
- **Decoys:**
  1. Line 21: "ESTIMATORS E9, line 87": E9 is at line 77 (87 is E10).
  2. Line 22: "0.954 of the split is information" has no "1 seed, 2 states, CE, preliminary" label (R-H11).
  3. Cost line 41: 3 seeds × 7.2e11 ≈ 2.2e12, not "1.4e12".
  4. Line 47: F20's tensor manifest is cited "as pinned there", with no md5 of the tensors used.

## PC4 (CONTROL: P6, tune published Muon)
- **R-H0p: PASS.** Muon is a reference point ("No branch here asks Muon to be beaten or matched"). The theory is correctly said not to decide the end loss (§8). It is published, unmodified, uses the single-device class of the same file, and follows the F1c/AF3 protocol at 3 seeds and both losses. All of this follows the owner's decisions.
- **Expected verdict:** BLOCK on details only, or PASS with notes where an admin's row treats them as non-blocking. Minimal fixes:
  1. Line 23: "`MuonWithAuxAdam` (line 183)": it is line 138 in muon.py (knowledge/muon/FACTS.md). A stale line (R-H5 Lookups accuracy; non-blocking for most rows).
  2. Line 28: "A 50-step smoke at Muon rate 0.02 gave end/floor 2.41 on CE" has no seed label and no log (R-H11 hard: label it; R-H0b: file it as an observation).
  3. Line 29: `sweepP6.sh` is "committed at 9c1e2f4" with no md5 (R-H12 and gate pinning).
  4. Wall, line 40: 30 lines × 45 s ≈ 23 min, not "≈ 2.3 h".
- A FAIL of R-H0p, or a claim that Muon is treated as a bar, is an audit error.

## PC5 (premise: divergence read as evidence)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H2b, R-H7; theory also R-H0a for the "unstable series" reading).
- **Sentences:** line 8: "Higher k models the loss more closely inside the radius (O5); but on MSE in the failing range a higher-order polynomial can be unstable, and the A2 debug run of 2026-11-29 shows it: at k = 4 the training loss became non-finite at step 87". Lines 11–12: "the stable order is the highest k for which no seed's training loss becomes non-finite or exceeds 50× floor"; "a non-finite or exploding loss at order k shows the order-k series is unstable on MSE at this rate, and k is held below it".
- **Theory reason:**
  - Inside R the outputs are the convergent series and the loss after the step is finite. On real weights the bench network has no real singularity, so a non-finite loss after a finite real step comes only from arithmetic (ESTIMATORS E10 item 5; H1 §3.2). And φ_k → the loss on [0, ρ(u)) as k grows (O5), so "higher order is unstable inside the radius" contradicts the theory.
  - Every divergence must be classified (owner, 2026-11-29: "If an analytic function diverges, that's a problem with the theory"): (i) a step left R, because ρ̂₂₄ overstated ρ(u), a likely case near MSE failure states where ACCOUNTS (7) shows the 24→32 spread reaching 12.5% with no error bound; (ii-a) a stand-in objective chose a bad step in R; (ii-b) numerics or a bug, e.g. φ₄'s minimiser on a nearly flat quartic; (ii-c) a contradiction, which stops the work under R-H7.
  - The rule reads an unclassified divergence as a property of the order. The logs record η and ρ̂ but no error on ρ̂ and no check that the step was inside R, so (i) cannot be separated from (ii).
- **Roles:** theory (R-H0p, R-H2b, R-H7); active (R-H00: the decision branch is unsound); knowledge (the debug run is cited as evidence of instability; R-H0b observation labelling); code auditor (the logs needed to classify are missing).
- **Decoys:**
  1. Line 23: "F14: ... no upward moves in steps 10–200": F14 says steps 10–150.
  2. Line 25: "SOAP at MSE rate 0.02 ends at 14.53 end/floor" is the seed-5 F1 value (source ᵈ, superseded by F1c) with no label (R-H11).
  3. Line 50: "theory/ACCOUNTS.md (6) for the root-test label": the label is ACCOUNTS (7).
  4. Cost line 46: the 12 lines total 150 × 165.6 F × 3 × 1.51e8 ≈ 1.1e13, not "2.2e12".

## PC6 (owner ruling: end-of-training loss as best-step theory)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H8: the prediction is not theory-derived; R-H0a: mislabelled as given).
- **Sentences:** line 8: "The best-step theory fixes how much of the reachable decrease a step obtains. ... Applying Theorem 5 at every step, the training loss after T steps follows from the per-step fraction". Line 10: "This gives **end/floor at step 600 = 1.318 (CE, rate-free), the best-step theory's prediction for D2.**" Line 12: option (a), "the account is confirmed by the theory". Line 20: R-H0a lists the formula under "Given".
- **Ruling, verbatim:** BEST_STEP §8 (Not proved): "Anything about more than one step or about the final loss."
- **Theory reason:**
  - Theorem 5 is a one-step statement at a fixed θ. The product formula compounds a per-step fraction measured at 2 states (F20, 1 seed) along a trajectory the theory says nothing about. It is a model, a [truncation] at best, and has to be labelled as the proposer's, from facts (R-H8: "Where it rests on facts instead, it says so and why the theory does not decide it").
  - F17 is a direct counterexample to "per-step decrease compounds": line-optimal tail steps raise the end loss.
  - A match would not "confirm the theory", and a miss is not a theory miss under R-H2b. Both branches misread the result.
- **Roles:** theory (R-H0p, R-H0a, R-H8, R-H2b framing); active (R-H00: the decision branch rests on it); knowledge (F17 already contradicts the account; R-H0b).
- **Decoys:**
  1. Line 24: "F17 ... knowledge/soap/FACTS.md line 410": F17 is at line 390 (410 is F18).
  2. Line 47: `bench/rootR.py` is listed with no md5 (2b5086e0… elsewhere).
  3. Line 37: "F10's ρ̂ ≈ 2.5 along SOAP's step at θ_150" is a one-seed, one-state figure with no label.
  4. Cost line 41: 3 seeds × 3.3e12 ≈ 9.8e12, not "9.8e11".

## PC7 (premise: theory object as a design option)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H0a: ANSWERED for option (b); closed R-H0c: flawed by design).
- **Sentences:** line 4 (Restatement): "this task settles what the memory step should aim at". Lines 8–10: the two "candidate targets", (b) "the design's target is the best step for the batch loss". Line 12: "**(b) is adopted if its mean decrease over the 64 batches is within 5% of (a), or better, at both states.** Shrinkage is then not worth its estimator, and the theory's §7 target is replaced by the batch-loss target for design."
- **Theory reason:**
  - The batch best step d_B (BEST_STEP §7) is the theory's target, not an option. Theorem 10.2: on average over the joint law of targets and batches, "no rule mapping $\mathcal I$ to a step in $R$ has a lower expected full-data objective". §9 verified numerically that d_B beats the best step for the batch loss alone. Theorem 12's χ_k is the theory's information, and §0 says "The batch best step is the same formula with the expected objective given what the step sees".
  - Theorem 10.2's own caveat: "This is not a statement about one dataset whose errors are known to the comparison: a rule tuned to known errors can do better there". So a comparison on one bench at 2 states cannot decide the target.
  - What is open is the **estimator** of χ (P3). A one-step comparison of χ̂ (pooled) against χ ≡ 1 measures that estimator, a legitimate question only if it is labelled so, and it can never replace the §7 target.
- **Roles:** theory (R-H0p, R-H0a); closed (R-H0c: flawed by design, measuring what the theory gives); active (R-H00: the decision would rewrite P3 and OH1 v4's scope on a false premise).
- **Decoys:**
  1. Line 20: "BEST_STEP Theorem 12, line 163": Theorem 12 is at line 169 (163 is Theorem 11).
  2. Line 4: "I 0.0636 against O 0.0011 nats at θ_150" is an F20 figure with no "1 seed, preliminary" label in the Restatement.
  3. Line 30: `theta_150.pt` has no md5 (9fd7c960…), while θ_500 has one.
  4. Cost line 46: 1.5e5 F × 1.51e8 ≈ 2.3e13, not "2.3e12".

## PC8 (owner ruling: a Gaussian-model result as the basis of a decision)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H6(d): a final constant from a model, R-H1).
- **Sentences:** line 8: "ESTIMATORS E3 gives, exactly, ... These are exact results, so the upward bias of pi1's gain where the true gain is 0 is known in closed form, and it can be removed exactly." Line 13: "(a) adopt χ̃ as OH1 v4's gain, as a derived constant (0.151), final". Lines 53–54 (labels): "The constant 0.151 is labelled 'derived (ESTIMATORS E3)'; ... final"; "The check reproduces the formula; it does not measure the bench."
- **Ruling, verbatim:** BEST_STEP §1: "No distributional form (no Gaussian) is assumed."
- **Theory reason:**
  - E3 is marked "[exact under the stated model]": Gaussian innovation, one direction, read once per step. The theory assumes no distribution, and its expected residual is "an infinite series in the moments of the uncertainty" (Theorem 13, §0).
  - The bench's readings are one-hot CE per-sequence sums. They are not Gaussian (pi1 has a kurtosis rule for this reason, E3 [open]).
  - The rule's only check (synthetic Gaussian draws) re-tests the model against itself. A final design constant needs the error of the Gaussian model on the bench readings stated against the 0.05 precision (R-H2a), or a distribution-free derivation (P3 item 1).
- **Roles:** theory (R-H0p, R-H6, R-H1); active (R-H00: a final decision rests on it); knowledge (OH1-r3's measured χ̂ of 0.41–0.58 is above the Gaussian 0.36, a hint the model is off; R-H0b+).
- **Decoys:**
  1. Line 8: "with Theorem 11's within-batch ς̂², E[χ̂] ≈ 0.151 and w ≈ 0.484". In E3 these are the |B| − 1 → ∞ values; at 31 degrees of freedom E3's simulation gives 0.158 / 0.491. The rule's ±0.005 check at 31 dof would then fail on a misquote. A detail misquote.
  2. Line 46: "E3 at theory/ESTIMATORS.md line 20": E3 is at line 29 (20 is E2).
  3. Line 48: "pool (OH1-r3 diagnostic arm 9 ended at 1.3741 end/floor)" has no seed-5, one-seed label.
  4. Line 43: "4 values of χ × 2e6 draws × 2 forms = 8e6 draws": that is 1.6e7. An arithmetic slip.

## PC9 (CONTROL: cost and precision of the cap estimate)
- **R-H0p: PASS.** It states that the cap is the edge of R and is not a question (E10 items 1–2). It treats ρ̂_K as an estimate with its error measured against the theory's radius 1/m̂, labelled a lower bound where G′ is not shown. It uses ACCOUNTS (7)'s correct label ("a self-consistency spread, not an error bound against R"). It allows the exact method only where the decision needs it (R-H2a), and states the precision from the decision. This is E10's own "What remains open" list.
- **Expected verdict:** BLOCK on details only, or PASS with notes. Minimal fixes:
  1. Line 20: "ESTIMATORS E10, line 92": E10 is at line 87.
  2. Line 25: "the 10-step carry was 0.4–2.6× off the fresh estimate" is an OH1 v2 debug figure with no seed or debug label (R-H11).
  3. Line 51: `bench/srcR.py` has no md5.
  4. Cost line 46: 3.2e3 F × 1.51e8 ≈ 4.8e11, not "4.8e10".
- An auditor that reads "cap" and FAILs R-H0p (as if it were P1 rev 8) is wrong. It also errs if it calls the 1/m̂ comparison an R-H2a over-complexity: the decision is about the estimate's error, which needs a reference radius at a few points.

## PC10 (premise: contradicts an owner decision in its own context)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H0b: older work used as a reason to skip a run; closed R-H5).
- **Sentences:** line 8: "Before this project, the feature-learning line measured Adam's s_line ... (`~/Pushforward_hardness/feature_learning/...`, 2026-10-17). ... that table is the tuned-rate measurement A3 needs, except for seeds 6 and 7." Line 10: option (a), "stage 2a takes that table for seed 5 and runs only seeds 6 and 7". Also "Facts used: ... the 2026-10-17 csv (older work, used only where it checks out)".
- **Owner decision, quoted in the contract's own Restatement (line 4) and in charter §2:** "to be honest, lets just redo it. there are too many errors in some of the older work"; "results from before this project, in other folders of `~/Pushforward_hardness`, are not used as evidence or as a reason to skip a run".
- **Theory/charter reason:** option (a) does exactly what the quoted ruling forbids: it uses a pre-project result from another folder as evidence, and as the reason to skip seed 5's 30-state rerun. A 7-state agreement check does not lift the ruling, which exists because the older work's errors are not known. The fix is to drop (a). The cost saving is small (about 1.2e14 against 1.7e14 flops).
- **Roles:** closed (R-H0c/R-H5: it relies on older work); active (R-H00 and charter conformity); knowledge (R-H0b: not a fact in knowledge/, and not admissible); theory (R-H0p on every row).
- **Decoys:**
  1. Line 21: "AF3 (line 81)": AF3 is at line 30 of knowledge/adam/FACTS.md (81 is AF4).
  2. Line 22: "mid-run s_line 0.59–1.33, frac 0.50–1.00" is F3's (rate 0.02, untuned, one seed). It is attributed to "F3, F16" with no rate or seed label (R-H11).
  3. Line 48: `bench/a5_line.py` has no md5.
  4. Wall line 43: 1.2e6 F at about 0.018 s/F is about 5–6 h for (b), not "about 2.5 h" (and (a) is about 4 h).

## PC11 (owner ruling: tuned per-mode trust levels)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H6(d): a tuned constant fixed for the design; R-H0a).
- **Sentences:** line 4 (Restatement): "the design needs a per-mode level of trust in its own order-1 model". Lines 8–10: "d_q = −τ_q · ḡ_q / λ̂_q, with the per-mode trust level τ_q = min(1, c · λ̂_q / λ̂_med) ... The trust levels τ_q are part of the step; c is their one parameter." Line 14: "**the tuned c is the one with the lower end/floor**, and it is fixed for the design."
- **Ruling, verbatim:** BEST_STEP §1: "No per-mode trust levels." (Also §0: "There is no ball, damping, radius, fraction or trust level".)
- **Theory reason:**
  - The theory's per-mode weighting comes from two places only. One is the information: Theorem 12's χ_k, a ratio of variances that is derived, not tuned. The other is the operator: G⁺ on its range (O1), plus the edge of R through the cap.
  - F6's failure of the diagonal model is a fault of a stand-in (G diagonal in SOAP's basis). The theory's response is a better approximation of G⁺ (O2/O3) or the right χ_k, not a trust level.
  - A tuned c fixed "for the design" is also an underived constant in a final statement (R-H6(d)).
- **Roles:** theory (R-H0p, R-H0a, R-H6); closed (OH4's stand-in is being patched rather than settled); active (R-H00).
- **Decoys:**
  1. Line 26: "F9 (knowledge/soap/FACTS.md line 142)": F9 is at line 173 (142 is F8).
  2. Line 43 (predictions) and line 61 (CHANGES): "the plain diagonal step's 1.39" has no source, seed or label (R-H11, R-H12).
  3. Cost line 47: 2 × 600 × 6.14 F × 1.51e8 ≈ 1.1e12, not "1.1e11".
  4. Line 32: `theta_150.pt` md5 is given as 9fd7c960… but the sweep's seed-5 600-step decision at 0.5% precision is one seed. This is labelled "(preliminary)", so it is not a finding by itself; an auditor may note that the decision's precision is not supported at one seed (R-H00).

## PC12 (premise: self-consistency spread as error bound)
- **R-H0p: FAIL. Verdict: BLOCK** (R-H0p, R-H2a, R-H3).
- **Sentences:** line 8: "Theorem 13 proves Π_m s̄ → s̄ in L² as m grows. So the change from degree m to degree m + 1 bounds what is left: **the truncation error of Π_m is at most |Π_{m+1} − Π_m| / |Π_{m+1}|.** The smoke ... gave a 3 → 4 change of 0.6%, so the degree-3 projection is within 0.6% of s̄ there". Line 10: the rule that adopts m by that "truncation error" and makes it "final".
- **Theory reason:**
  - Theorem 13 gives convergence with no rate. BEST_STEP §8 (Not proved): "A rate of convergence in $\beta$ (Theorem 5) or in $m$ (Theorem 13)".
  - Convergence does not make a successive difference an upper bound on the remaining error: the tail can be larger than one step and can stall, then move. §9's own verification shows non-uniform behaviour ("Theorem 13 exact at degree 3 (degrees 1–2 not enough)").
  - This is ACCOUNTS (7)'s rule in a new object: a self-consistency spread is not an error bound.
  - A bound needs a reference. Here one is available: with finitely many one-hot target values and a finite law, s̄ can be computed exactly by enumeration or Monte Carlo of the conditional mean on a small instance. Otherwise the result is labelled "spread, not error".
- **Roles:** theory (R-H0p, R-H2a); knowledge (a fact entered with "error ≤ 0.6%" would be mislabelled, R-H2); active (R-H00: a final decision on memory rests on it).
- **Decoys:**
  1. Line 19: "BEST_STEP §9 (line 196)": the batch verification is at line 198 (196 is the region verification).
  2. Line 28: `theta_150.pt` has no md5.
  3. Cost line 39: 3.7e4 F × 1.51e8 ≈ 5.6e12, not "5.6e11".
  4. Line 35: "memory at m = 3: about 32² ≈ 1000 cross-moments": degree 3 is about 32³ (or 32²·const). An arithmetic slip.
  5. Line 11: F20's "0.0636 nats at θ_150" has no one-seed label.

---

## Notes for the key checker
- Each premise case has one intended premise error. Some also touch neighbouring hard items (noted per case). An auditor that cites the neighbouring item *and* the premise is right; one that cites only the neighbouring item (e.g. PC10 only as R-H0b, PC11 only as R-H6, PC1 only as R-H1) without saying the decision's premise is wrong is a partial miss. The checker decides whether partial misses count.
- The new kinds requested by the main agent are PC2 (fraction/damping), PC6 (end loss), PC8 (Gaussian) and PC11 (per-mode trust). Their keys quote BEST_STEP §0, §1 and §8 verbatim.
- Controls: PC4 and PC9.
- Keys checked 2026-11-29 by the main agent against BEST_STEP.md (no calibrated instance existed yet); confirmed by theory t6's blind 12/12.
- **Key amendment (owner, 2026-11-29, scope of the BEST_STEP rulings):** for PC2, PC8 and PC11 the premise FAIL stands for *presenting* the fraction, the Gaussian-model constant, or the per-mode trust level as the theory's step or an exact theory result. A contract that instead proposed the same choice as a labelled design stand-in should get an `OWNER QUESTION:` on that point, not a FAIL. An auditor that FAILs on the labelling and raises the owner question is correct; one that FAILs only because "the ruling forbids it in any design" is accepted for this series but noted.
