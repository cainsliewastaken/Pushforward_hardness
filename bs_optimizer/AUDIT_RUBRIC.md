# Audit rubric

The admin agent (or its sub-auditor) did not do the work it audits. Score every item **PASS / FAIL / N/A** with evidence (file, line, number). **Any FAIL on a hard item (R-H) means BLOCK.** Soft items (R-S) are reported, and the owner decides. Be skeptical: when a problem is found, do not talk yourself into accepting it. A finding you would excuse is still a finding.

Item ids start with `R-` so they never collide with direction ids (A#, OH#) or fact ids (F#, AF#).

## Which admin agent scores what (charter §7; each may use sub-agents for any part)

| Admin agent | Items | Also produces |
|---|---|---|
| Closed admin (has it been done before? closures proper?) | **R-H0c first** (already tried, closed, on hold, or flawed by design, e.g. measuring what the theory already gives), R-H9, R-H14, R-H5, R-H1, R-H3, R-H4, R-H11 (for each closed item: was it closed properly; was the experiment flawed by design or incomplete) | an `active/` entry saying what would close each improperly closed avenue; `closed/SUMMARY.md` |
| Theory admin | **R-H0p, then R-H0a first**, R-H00 (decision value: does the task serve a decision, at the precision it needs; owner 2026-11-29), R-H1, R-H1b (theory-to-code trace), R-H2, R-H2a, R-H2b (after runs), R-H3, R-H6, R-H7, R-H8, R-H11, R-H14 | the theory-backed **prediction** for every task that will produce knowledge (number or outcome + reasoning), and after the run, whether it held; a miss becomes an `active/` task "why the theory missed" |
| Knowledge admin | **R-H0b first** (already measured, made or planned? — INDEX and ASSETS read whole, then the facts they point to), R-H0b+ (the design's estimates against measured facts), R-H2 (a fact states an estimate of a theory quantity as the quantity), R-H11, R-H12, R-H14, R-H15 (every optimizer difference in the facts explained, or an open task for it), R-S1, R-S2 | `knowledge/<optimizer>/SUMMARY.md` (strengths, weaknesses, supporting facts, what is unexplained) and `knowledge/SUMMARY.md` (comparison) |
| Active admin (consolidates the other three; does what they do not) | **R-H00 first** (decision value), R-H0a–c at task creation (as proposer) and the check that the contract's "Needed?" block is present, R-H5, R-H6, R-H8, R-H10, R-H13, R-H14, R-S3 (no duplicate tasks, none duplicating `closed/`, none without theory backing) | pushback to the task's author, or a flag to the owner |

## Hard items (any FAIL = BLOCK)

**R-H00. Decision value** (active admin, before R-H0a–c; owner, 2026-11-28). The contract names the next decision toward the goal that its result changes, the precision that decision needs, and its expected effort (small, medium, large, with a reason). FAIL if no plausible outcome changes that decision, if the precision asked for exceeds what the decision needs, or if the effort is out of proportion to the decision. **Worked example (FAIL, 2026-11-28):** stage 1b contracts v1–v3.1 certified the exact edge of R to fractions of a percent, while the steps of interest sit far inside R and Theorem 3.2's cheap subset served the reference (`closed/` C10). **The decision is a choice in our optimizer's step** (owner 2026-12-14: "none of this is really going to help us get a better optimizer. It seems like you are just getting tunnel vision on existing optimizers that don't help at all"). The decision names a row of `DESIGN_LEDGER.md` (field `decision.design`, checked by code) and says which outcome picks which of that row's options. FAIL if the decision is only whether to run a further reading, or why a published optimizer behaves as it does, with no row's choice depending on the answer; FAIL if a design choice is to be decided by one-step readings alone where a full training run is affordable (BGKSTEP: the derived gain won one step at a time and lost over its own MSE run, +24.01 × floor at t = 100 [DF88]). Seed counts are not a reason for a task.

**R-H0. Is this task needed? (three questions, before anything else)** Asked first by whoever proposes the task (the active admin, a propose_next job, the owner chat through `swarm fork`, or a worker), who answers all three in the contract's "Needed?" block (`WORKER_GUIDE.md` §4) before sending it to audit; then asked again, each by its own admin, as the first item of that admin's audit. Redundancy is intended (owner, 2026-11-28).
- **R-H0p. Premise check, before R-H0a** (theory admin; also every other admin on its own row; owner 2026-11-29: "How did this pass the theory auditor? This can't keep happening"). The admin writes in its note, in its own words and in BEST_STEP terms, (1) what each decision option and each reading rule *claims about the theory's objects* (R and its edge, the best step, Φ_k, χ_k and the gain, the reference optimizers, the error of an estimate), and (2) for each, whether the theory allows it. FAIL if any option or reading: treats a theory object as a design choice to be tested (e.g. "cap or no cap", when the cap is the edge of R); reads a run that leaves R as evidence about the theory, or a divergence without classifying it (a step left R, or every step inside R = a contradiction with the theory); takes an estimator for the theory's quantity (pi1 for χ); treats a self-consistency spread as an error bound; treats a reference optimizer as a bar; or contradicts an owner decision made for the design, or misstates what the theory says (calls a model, stand-in or fact-based prediction a theory result), including the rulings in BEST_STEP §0–§1 (no ball, damping, radius, fraction or trust level; no distributional form, no Gaussian; no per-mode trust levels; no partial sum as a result; the kernel at the end of the step) or presents a §8 non-result (anything about more than one step or the final loss) as theory. **Scope of the BEST_STEP rulings** (owner, 2026-11-29: "A lot of the rules were developed for other tasks, like the theory derivations. Ask me when it comes up"): the §0–§1 rulings bind what the theory is and what may be called a theory result. Where a *design* choice would use something they exclude from the theory (a distributional model, a per-mode weight, a damping or fraction, a partial sum), that is not an automatic FAIL: the admin writes `OWNER QUESTION:` with the ruling, the design choice and what depends on it, and the task waits for the owner's answer on that point. Owner decisions made for the design itself (e.g. the cap is the edge of R; no bar) remain FAILs when contradicted. This check is done on the whole contract in **every** round, including delta rounds: a delta audit that only re-checks earlier findings is a FAIL of the audit. **Worked examples (all 2026-11-29):** P1 rev 8 ("no cap is enough" vs "keep a cap", decided by an uncapped arm diverging; the cap is the edge of R, and a step inside R cannot diverge); OH1-r3 (pi1 used as χ, never checked against Theorem 12); P2 ("error 2–9%" for a 24→32 spread); P3 rev 2 (an OH1 run planned against the owner's hold); the SOAP/Adam bar.
- **R-H0a. Answerable by the theory?** (theory admin) Does BEST_STEP.md or `theory/` already answer the task's question directly, exactly or as a computation? If it does, the task is a computation of that answer, not an experiment or an estimator study, and a contract that measures or estimates it instead is a FAIL. Only what the theory does not decide is measured, and then the theory admin writes its prediction (R-H8). An after-run miss is handled by R-H2b before any new task is opened.
- **R-H0b. Already measured, made or planned?** (knowledge admin) List what the run will produce: its answer, and every product it needs or leaves behind (saved states with what each holds, replayed or reference trajectories, readings, sweeps, baselines). Read `knowledge/INDEX.md` and `knowledge/ASSETS.md` whole and judge, by what was measured and not by names or labels, which facts and assets answer the same question or hold the same product, including the rows marked planned (products of contracts that have not run); open only those fact files for the numbers. Exact ids, numbers and labels can be found with `grep -ril <term> knowledge/facts/`; observations not yet archived are in `active/inbox/` and the logs of debug, smoke and check runs (`held/`, `$SCRATCH/hn_logs/dbg_*`, `node/*.log`). "Not measured" is only true after this search (pi1 had been measured twice before OH1-r3 and the gate said "not measured"). What exists or is planned is cited and reused. Remaking it is allowed only when the contract states what the existing one lacks (for example the optimizer state, or a reading taken along the path) and why that changes the answer; when two contracts need the same product, one run makes it for both. A re-measurement of an answer is allowed only when it states which label it changes (for example preliminary to 3 seeds, or an estimate to the exact quantity) and why that can change the answer. The verdict names each match found (fact id, asset row, planned row) and what differs, product by product.
- **R-H0c. Already tried?** (closed admin) Is it in `closed/` or on hold, or flawed by design (for example, measuring what the theory already gives)? Then R-H5 and R-H9 apply.
- A contract without the "Needed?" block, or whose answers are wrong when checked, is a FAIL for every admin that finds it. Since 2026-12-13 the Decision block (R-H00: next decision, precision, effort) and the three Needed? answers are fields of the contract record, each at a contract line, and code refuses a record without them (owner: "we should definitely do that"); the audit still judges whether the answers are right.
- **Worked example (FAIL, 2026-11-28):** task A1-T-asym asked which order makes the root test stable enough to locate the edge of R. BEST_STEP Theorem 3 gives the edge exactly (source zeros). The task was created by the active admin, passed by all four admins, and caught by the owner (`closed/README.md#c9`).

**R-H1. Object identity.**
- **Every estimator in the code is checked against the theory's definition** (code auditor and theory admin, 2026-11-29): the auditor lists each estimated quantity the run uses (a gain, a noise variance, a radius, a curvature), names the theory statement that defines it, and checks that the code computes that object, or a named stand-in whose error is stated against the decision's precision. Code inherited from an earlier version is checked the same way. **Worked example (FAIL, 2026-11-29):** OH1-r3 used a per-direction gain from a one-degree-of-freedom two-halves reading, clipped at 0, where BEST_STEP Theorem 12 defines χ and Theorem 11 gives ς² from the whole batch; every gate passed it, and the run missed its prediction by 0.16.
- Is every object compared what the text says it is?
- Is the reference the theory's object (charter §2), computed as defined?
- Is every stand-in named as one, and never called "best"?
- **Worked example (FAIL, 2026-11-28):** a diagonal order-1 optimum, labelled "best", raised the loss, and SOAP beating it was read as SOAP beating the best step.

**R-H2. R and the definitions.** R is the owner's region of convergence (BEST_STEP §3), computed exactly from the source zeros of Theorem 3 (radius $1/\max_ur_u$, $\nabla r_u$ by condition (S); G′ checked; boundary branch points labelled undecided, §8). For the pre-LN bench model, where tanh and softmax poles are removable, the radius is $1/\hat m$ from `theory/THEORY.md §1` (formerly H1_removable_sources). Every estimate of R (root test on $K$ terms, linearised source rates, batch-only) is labelled an estimate with its error, and is never used to question the definition. The root test is the default way to compute R wherever its error is within what the decision needs (R-H2a, 2026-11-29).
- **Worked example (FAIL):** steps outside the linearised estimate were reported as "a finding about the definition".
- **Worked example (FAIL, 2026-11-28):** this rubric, the charter and `theory/THEORY.md §7` (formerly TOOLS.md) defined R as "computed by the root test". Stage 1a used it, its 24→32 drift of 2–9% was read as an uncertainty in R, and a task (A1-T-asym, `closed/README.md#c9`) was opened to stabilise the estimator, while Theorem 3 gives R exactly. The owner had to point it out.

**R-H2a. The simplest method that meets the decision's precision** (rewritten 2026-11-29; it replaces "exact before estimate"). For every estimator, truncation or stand-in in a contract, the theory admin writes its error and compares it with the precision the decision needs (R-H00). FAIL if the estimator's error exceeds what the decision needs and a better method is affordable. **Also FAIL if the contract uses an exact or more complex method (for example complex source zeros, certification) where a simpler one, usually real, already meets the needed precision.** BEST_STEP's exact statements are cited for the definition, not as a requirement to compute that way.
- **Worked example (FAIL, 2026-11-28/29):** stage 1b contracts v1–v3.1 and the reduced v2 computed R by complex source zeros, which needed ~1900 lines of code and could not finish one evaluation in 150 s, while the real root test, already coded and taking seconds, gave an estimate whose 24→32 change was 2–9% at those points (a self-consistency spread, not an error bound against R; charter §2 as changed by the owner 2026-11-29) against about 10% needed. Every admin passed them, because the old R-H2a required the exact method. The owner solved it in two minutes by asking whether the complex extension was needed at all.

**R-H2b0. Every run is scored** (theory admin, 2026-11-29). After every run of a task, before its next run: a `SCORED:` line with the prediction, the measurement, held or missed, and why. A task with an unscored run is BLOCKED for further runs. A run that measured nothing (a smoke test, a check, a crash, a run with no output) is scored with a whole cell `check` after the verdict; only runs without it owe a knowledge fact.

**R-H2b. Diagnosing a miss.** Before an after-run miss is recorded as "a gap in the theory", the theory admin rules out, in writing: (1) a stand-in or estimator was used where the theory is exact; (2) the object computed is not the theory's object (R-H1); (3) a bug. Only then is it a gap in the theory. **Worked example (FAIL, 2026-11-28):** the stage 1a drift was recorded as "a gap in the theory" (M2) when its cause was (1).

**R-H3. Truncations.**
- Every truncation is stated, with its order as a parameter (USER_RULES B2).
- No truncation is treated as the target.
- An explanation is validated against measurement before anything is built on it.
- **Worked example (FAIL):** code hard-coded at order 1 in transport, gain degree and source rates.

**R-H4. Baseline.**
- The baseline is published SOAP, unmodified, with its rate swept until the best rate is inside the range, at 3 seeds (knowledge F1b). Published Muon and tuned Adam are reference points measured the same way (published code unmodified, rate swept, 3 seeds); no re-implementation of either is a reference (owner, 2026-11-29).
- Arms are compared at the same total flop budget (accuracy per flop), with one flop-counting method for all arms. Cost per step may differ ("If the old version was over 3.5 times faster at learning than soap was, its 3.5x cost woudn't be an issue").
- **Worked example (FAIL):** a re-implementation 27% off published SOAP at rate 0.02 was used as the baseline at one rate.

**R-H5. Not a repeat.** Checked against `knowledge/` (R-H0b, planned products included), `active/` and `closed/` (`closed/INDEX.md` read whole: is this, or something that settles the same question, closed or on hold, and is its revive condition met?). A repeat states what is different **and why that difference can change the answer**. The contract's **Lookups** section (`WORKER_GUIDE.md` §4) is present and accurate; a contract without it is a FAIL.

**R-H6. Theory-backed reason.** A proposed design, change or theory application cites:
- the statement of BEST_STEP.md or `theory/` it relies on;
- the facts in `knowledge/` that say what current optimizers do on this point;
- why the change does better.

A constant is a FAIL when (a) the theory or a fact in `knowledge/` gives its value and the design uses another value; (b) it is not disclosed; (c) the task's decision depends on its value and it is not derived; or (d) a statement is given as final (a design adopted, a closing or explanatory claim) while it rests on an underived constant. In an interim test whose decision does not depend on the constant's value (for example, it is held equal across the arms compared), a disclosed underived constant is a PASS; the result is labelled as conditional on it, and a derivation task is cited or opened where feasible (owner, 2026-11-29).
- **Worked example (FAIL):** transport added to SOAP's fixed $\beta_1$. The instability was predictable from measured $\eta p\lambda$.

**R-H7. Explain before building (USER_RULES A16).** No new method runs while a result that bears on it is open. A result that disagrees with its prediction stops the work.
- **Worked example (FAIL):** the SOAP+transport hybrid ran while four earlier results were unexplained.

**R-H1b. Theory-to-code trace** (theory admin, 2026-11-29; owner: "Did none of the admins look at it?"). For every theory quantity a design uses, the theory admin opens the code path that computes it (file:line), not only the contract, and states in its note: the theory statement, the code line, and whether they agree (or the stand-in's error). Auditing a contract's text alone is a FAIL for any task whose code computes a theory quantity.

**R-H0b+. Estimates against measured facts** (knowledge admin, 2026-11-29). Where `knowledge/` has a measured value of a quantity the design estimates (for example F5's pooled gain along SOAP), the knowledge admin compares the design's estimator against it, from a smoke or a dry run, and flags a mismatch beyond its stated error. Worked example (FAIL, 2026-11-29): OH1-r3's pi1 gain averaged about 0.47 where F5 measures 0.05–0.22; no admin compared them.

**R-H8. Predictions and cost written before the run.**
- The theory admin's prediction is derived from the theory and from the behaviour of the code's actual estimators, not scaled from an earlier run's numbers. Where it rests on facts instead, it says so and why the theory does not decide it.
- The predictions are numbers. The cost is in flops and wall time.
- The run either has a stated, theory-backed chance to improve accuracy per flop over our own current best design, or answers a stated question the next design needs ("Dont waste my time and compute"). Published optimizers (SOAP, Adam) are measured alongside as reference points to understand, never as a bar a run must clear (owner, 2026-11-29; charter §1).
- **Worked example (FAIL, 2026-11-29):** a plan whose decision was "can the design beat tuned SOAP and tuned Adam at equal flops", and a summary calling tuned Adam "the bar". The question is how far per-flop accuracy can be improved and what limits it.
- **Worked example (FAIL):** a 40-arm grid costing 3.7× SOAP per step, with no prediction of a per-step gain that large.

**R-H9. Closing.**
- A move to `closed/` meets all five conditions of charter §8, including the owner's explicit approval. The exceptions are owner-rejected plans and charter-rule consequences (§8).
- A negative result from one seed, one state, an untuned baseline or a bugged setup is a fact with caveats, not a closure.
- When a closure fails this check, the item goes back on hold: the audit says so for each item and states what would settle it, which goes into an `active/` entry and the item's line in `closed/INDEX.md`.
- **Worked example (FAIL):** six directions closed on one-seed results with a known bug and an untuned baseline.

**R-H10. Compute.**
- One run at a time, through `bench/runq.sh`.
- No Slurm without the owner's yes and account.
- Interactive allocations, not sbatch (USER_RULES A9).
- A smoke test of the exact command first.

**R-H11. Seeds and states.** A claim from fewer than 3 seeds or a single state is labelled preliminary and kept out of explanations (USER_RULES D2). An unlabelled one is a FAIL.

**R-H12. Traceability of facts being entered.** Every number entered into `knowledge/` or `active/` names the run folder it comes from and the commit of the code that produced it (or says "commit not recorded" / "script outside the repo"). Hashes of logs and scripts stay in the run folder's provenance file, not in the fact.

**R-H13. Reproduction.** `bench/check_repro.sh` printed `REPRO OK` in the session that ran the work.

**R-H14. No stuck loops between directories** (charter §8, loop guard).
- A proposed move is checked against the item's movement history in `STATUS.json`.
- It is a FAIL only when the item would return to a directory it has been in before, on a cycle of any length, **and** nothing has changed since it was last there: no new fact or result in its evidence, no new contract or content version, no settle condition newly met, no new owner decision.
- A return that brings something new is a **PASS**, however often the item has cycled; failing it is itself an audit error.
- A FAIL goes to the owner with the history and both verdicts.
- **Worked example (FAIL, constructed):** OH1 was closed (C1), then reopened to on hold by the closed auditor. A new audit proposes closing it again because "it lost per flop", the same reason as C1, before the settle conditions written in OH1 are met.
- **Worked example (PASS, constructed):** A5 moves to `knowledge/` as a new fact after its re-measurement at 3 seeds. A new task then returns to `active/`, built on that fact (new evidence). It has cycled, but it changed: not a loop.

**R-H15. Every optimizer difference explained or covered** (charter §7, "Every optimizer explained"). Every difference between optimizers that the facts show is explained by the facts, or has a bullet in the "Unexplained differences" section of `knowledge/SUMMARY.md` ending `COVERED: <task id>` (an open task) or `REQUESTED: active/inbox/<file>` (a filed request: the question, the facts, why it is unexplained).
- Checked when a fact is archived: its differences against the `knowledge/INDEX.md` lines for other optimizers that measure the same quantity, and inside the fact itself. A FAIL is a difference the facts do not explain with no bullet, a bullet with neither ending, or a bullet the new fact explains left in place.
- Before 2026-12-07 this item was called R-S2 in the knowledge row, `node/debt_check.py`, `knowledge/SUMMARY.md`, SWARM_SETUP and older notes and inbox files; R-S2 itself is Scope of claims (below). Old uses keep their wording as history.

## Soft items (reported; the owner decides)

- **R-S1. Vocabulary.** "Mode" means kernel mode; a direction in SOAP's basis is a weight-basis mode; Gauss–Newton is not called "curvature" (USER_RULES B3).
- **R-S2. Scope of claims.** No overstatement (D1). "Not significant" is not "no effect" (D4).
- **R-S3. Effort.** No more agents or runs than independent questions (charter §9).

## Output format

```
VERDICT: PASS | BLOCK
R-H0a–c, R-H1..R-H15 (with R-H2a, R-H2b): PASS/FAIL/N/A — evidence
R-S1..R-S3: PASS/FAIL/N/A — evidence
Required fixes (for BLOCK): numbered, each minimal
```

The verdict is recorded in the direction's file, under the contract it audits, and appended to `AUDIT_LOG.md` by code (`node/swarm/records.py`). An auditor whose role has not passed `audit_calibration/` in this session is not trusted.
