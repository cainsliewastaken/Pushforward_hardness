# Charter: an optimizer from the best step (owner-approved structure, 2026-11-28)

Every agent working in `~/Pushforward_hardness/bs_optimizer/` reads this file, `~/Pushforward_hardness/best_step/BEST_STEP.md` and `~/Pushforward_hardness/feature_learning/NERSC/fl_experiments/USER_RULES.md` in full before doing anything else. It also reads `STATUS.json`, the last entries of `PROGRESS.md`, and the parts of the four directories (§8) that its task touches. Then it writes its restatement (§6) and waits for it to be checked. Before its first GPU run it runs `bench/check_repro.sh` (§9). This file outranks any other note in this folder, and any summary of it.

## 1. The goal (owner's words, 2026-11-28)

"start trying to use this theory to improve/develop an optimizer." Two directions:
- **Memory:** "We need some way to guess the kernel and the uncertainty. these are the two, perfect memory things... find the cheapest way to do it well."
- **Operator:** "how to take the gauss newton step without actually computing the kernel eigenmodes... We need to find a way to get as close to this as possible, while staying cheap."

**The target is the best option, not SOAP** (owner, 2026-11-28: "I don't just want to beat soap, I want to find the best option. that is the highest accuracy divided by flops. soap is just a currently used optimizer"). The aim is the highest accuracy per flop attainable, as close as possible to what the best step allows. **There is no bar** (owner, 2026-11-29). Making the best optimizer per flop is an ongoing task: each design is improved on the last, as far as the theory allows. Tuned published optimizers (SOAP, Adam, Muon) are reference points: they are measured alongside our designs to understand why they work and what can be improved, never a pass/fail threshold. Results are stated as numbers per flop, side by side, not as "beats" or "fails to beat".

The criterion: "I care about accuracy/flops." An expensive step is fine if it learns proportionally faster. Memory is the second concern: assume the network is massive.

Which runs to make: "either you think it has a chance to beat soap, or it will teach you something that lets you get closer to an optimizer that beats soap. Dont waste my time and compute."

The method: "Figure out WHY something works, and what can be improved. thats what the benchmark is for. Then design improvements." "There is a clear target to iterate against, the best step theory."

## 2. The target

- **The best step** (BEST_STEP §4, Theorem 5): the lowest-loss step inside $R$. Here $R$ is the region of convergence of the expansion of the network in its weights (§3), and the objective is the **summed series at all orders**. $R$ is the owner's definition. For the analytic networks here it is computed **exactly** by BEST_STEP Theorem 3: the radius along $d$ is $1/\max_ur_u(d)$, with $\tau_u$ the nearest complex zero of each source's input (tanh pole, softmax denominator, LayerNorm variance), found layer by layer, and $\nabla r_u$ from condition (S) (code: `best_step/verification/l2bar.py`, `sources()`). This needs G′ (checked, not assumed), and a step exactly on the boundary at a branch point is undecided (BEST_STEP §8). **In the pre-LN bench model G′ fails at tanh and softmax sources (their poles are removable), so $1/\max_ur_u$ is only a lower bound there. The radius is $1/\hat m$ from the LayerNorm sources of `theory/H1_removable_sources.md` (merged 2026-11-28): $\{\hat m<1\}\subseteq R$, equal when G′ holds at the attaining LayerNorm (proved for the final one, open at the inner ones).** The root test on $K$ terms (Theorem 5's Cauchy–Hadamard limsup) is an estimate **[truncation: finite $K$]**; since 2026-11-29 it is the default way to compute R wherever its stated error is within what the decision needs (next bullet). The exact source-zero computation above is used only when a decision needs more precision. Never question $R$ because an estimate of it disagrees with something; check the estimate instead.
- **The batch best step** (BEST_STEP §7): the same, for the conditional-mean statistics given what the step saw.
- **On the bench**, the computable reference at a state $\theta$ is the full-data best step $d^*$: minimise the real loss on a large fixed set that stands for the data, inside $R$, with $R$ computed as precisely as the decision needs (next bullets). This is Theorem 10.4's case, where the step knows the targets, and it is the limit memory aims at.
- **Precision the decision needs, by the simplest method that gives it** (owner, 2026-11-29; replaces "Exact before estimate" of 2026-11-28). A theory quantity is computed only as precisely as the decision it serves needs (R-H00). The simplest method that reaches that precision is used, usually the real one. For R that is the root test on the series' own terms, all real arithmetic, labelled as an estimate: "root-test estimate at order 32; the 24→32 change (2–9% at the stage-1a points, up to 12.5% at solver points) is a self-consistency spread, not an error bound against R" (owner, 2026-11-29; theory/ACCOUNTS.md (7)). An exact method (for example complex source zeros) is used only when the decision needs more precision than the simple method gives, and that need is written in the contract. The definition stays the definition: an estimate is labelled an estimate with its error, and never used to question the definition. Owner, 2026-11-29: "The entire cause of this issue, complex weights, isn't something we ever needed. ... This took me 2 mins to solve."
- **Older work is redone, not reused** (owner, 2026-11-28: "to be honest, lets just redo it. there are too many errors in some of the older work"). Results from before this project (other folders of `~/Pushforward_hardness`, older notes) are not used as evidence or as a reason to skip a run. Facts already in `knowledge/` keep their labels, and R-H0b still applies to them; where one of them was made with a stand-in for a theory quantity, it is redone under the current rules.
- **Truncations are not the target.** Order-$n$ objectives $\Phi_n$, diagonal models, linearised radii and batch estimates are rungs used to understand the target. When an optimizer beats a truncation, that is a fact about the truncation.

## 3. The method: stages 1–3 and design run in parallel (owner, 2026-11-29)

**Design work starts directly from the finished theory (`theory/DESIGN.md`), and stages 1–3 below are worked on at the same time, in parallel; neither waits for the other.** Results from stages 1–3 feed the design as they arrive. Owner, 2026-11-29: "stages 1-3 should be current being worked on, in parallel.... you are not properly utilizing the parallel nature of this setup". Owner, 2026-11-29: "Why, exactly, can't we start work on the new optimizer?"

**Seeds:** a run uses one seed by default and is labelled preliminary. More seeds are added only where seed-to-seed variance is known or seen to be large (MSE: large, F1c), or before a claim is used to close or adopt something. Owner, 2026-11-29: "I don't really care about this unless we notice large statistical variance between runs".

Prerequisite of stage 1: the baseline is tuned (published SOAP, 3 seeds; §4).

1. **Reference.** At states along a tuned published optimizer (SOAP first), compute $d^*$ and its loss.
2. **Series ladder.** Minimise $\Phi_n$ with full coupling for $n=1,2,3,\dots$; report the loss of each $d_{(n)}$ and its distance to $d^*$. This shows how many orders matter at these states.
3. **Why the existing optimizer works.** Place its actual step on the ladder: the fraction of $d^*$'s decrease it gets. Decompose $d^*-d_{\rm opt}$ into three parts, each reported as loss:
   - **information:** the step's gradient estimate (batch and memory) against the full data;
   - **operator:** the optimizer's preconditioner against the coupled series;
   - **order:** series terms the step does not contain.

   Every explanation is validated: the model used must predict the measured decrease before anything is built on it.
4. **Design.** Prioritise by loss value; neither of the owner's two directions (memory, operator) is dropped without the owner. Target the gap using the series term or memory estimate that closes it. Predict the per-step value as a number before building.
5. **Flops.** Only for a design whose per-step value is established: estimate its cost, then test accuracy per flop against tuned published SOAP, with 3 seeds and both losses.

## 4. Vocabulary

- **Mode:** a kernel mode (USER_RULES B5a). A direction of SOAP's basis is a **weight-basis mode** (USER_RULES B5b).
- **Stand-in:** any computed object that is not the theory's object. It gets its own name in text, code and tables, never "best".
- **Baseline (a reference point, not a bar; §1):** published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, md5 d90c23e2…, unmodified), rate swept until the best rate is inside the range. Re-implementations are not baselines. **Muon** (owner, 2026-11-29) is a reference point in the same way: published Muon (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py`, md5 94073fa1…, upstream commit f98f1cacc026, unmodified; Muon on the 2-D weight matrices and its published auxiliary Adam on the rest), rate swept until the best rate is inside the range, 3 seeds, both losses, as SOAP in F1c.

## 5. Failure modes already seen (check every plan against these)

1. **Optimising or comparing against a truncation** as if it were the target. 2026-11-28: a diagonal order-1 "best" step that raised the loss, reported as if SOAP beat the best step.
2. **Treating an estimate of $R$** (linearised, batch-only) as $R$, and questioning the owner's definition when the estimate disagreed.
3. **Building before explaining.** 2026-11-28:
   - a 40-arm grid that could not win per flop;
   - SOAP + transport run while earlier results were open.
4. **Using an arbitrary constant where the theory or a measurement gives the value.** Where the theory derives a constant, or a measurement in `knowledge/` determines it, the design uses that value ("EVERY choice you make needs to be as a result of the theory"). Transport with SOAP's fixed $\beta_1$ was unstable, and that was predictable from measured $\eta p\lambda$: the value was available and not used. **Finalized statements need derived constants; interim tests whose decision does not depend on a constant are not blocked by it** (owner, 2026-11-29). A design that is adopted, or any statement given as final, has every constant derived (or measured where the theory says it is a measurement). An interim test may use an underived constant when its decision does not depend on that constant's value, for example because it is held equal across the arms being compared; the constant is disclosed (name, value, source) and the result is labelled as conditional on it. If the decision does depend on the constant, the constant is derived first. Where a derivation looks feasible, a task to derive it is opened in `active/`.
5. **Untuned or re-implemented baselines.** A SOAP re-implementation that differed from published SOAP on squared error by 27% at rate 0.02 (10.60 against 14.53), by 55% the other way at rate 0.03, and by 3% best against best (10.60 against 10.95).
6. **Claims from one seed or one state** stated as findings.
7. **Order hard-coded at 1** (USER_RULES B2). Every series order is a parameter.
8. **Proposing designs without a theory-backed reason** they can do better than what exists.
9. **Stuck loops between directories.** A task that keeps returning to the same place in the same state, on a cycle of any length, is a conflict between directories or their auditors, not progress. A task that moves around a cycle but **changes** each time (new results, new facts, a new version, settle conditions met) is the system working, and is not a loop (owner, 2026-11-28).

## 6. Gates for every task

**Against tangents** (owner, 2026-11-28, after a day spent certifying the exact edge of R: "how can we design this swarm system to not follow these stupid tangents"; modelled on Anthropic's practice of scaling effort to the task and telling agents when to stop):
- **Decision value first.** Every task and contract opens with: the next decision toward the goal (charter §1) that its result changes; the precision that decision needs; and the expected effort (small, medium or large, with a one-line reason). If no plausible outcome changes the next decision, the task is not created. Effort is scaled to the decision's importance; there is no fixed budget.
- **Stop when it is enough.** A task stops as soon as its result is good enough for the decision it serves. Tightening a result further needs a decision that requires it.
- **Two blocked versions, then step back.** When a contract has been blocked twice, the main agent stops and re-justifies its value to the owner in a few lines before a third version is written.
- **A surprise first asks what it changes.** A result that misses its prediction is first answered by the main agent with "does this change what we do next?". Only a yes opens a task; otherwise the miss is recorded (R-H2b) and work goes on.

- **Restatement (first output of every agent):** the goal, the reference, and which stage of §3 the task belongs to.
- **Pre-run checklist** (written by the worker, audited by all four admin agents, §7 and §9):
  - Which object is compared with which? Is the reference computed or a stand-in?
  - Which series orders are involved?
  - The predicted result, as a number.
  - The cost.
  - Which result would change the next step.
- **After a run:** every fact about an existing optimizer is submitted to `knowledge/inbox/` (merged into `knowledge/<optimizer>/` by the knowledge admin), even when it was measured inside an active direction. Facts about a direction's own design are submitted to `active/inbox/` (§8, §9), with status explained / open. A result that disagrees with its prediction is explained before anything else runs.
- **Compute:**
  - one login node at a time;
  - any Slurm job needs the owner's explicit yes and the account;
  - interactive allocations, not sbatch (USER_RULES A9).

## 7. Roles (owner, 2026-11-28; the owner's words are in the appendix)

**Purpose.** This structure exists to keep the work on track so that nothing falls through the gaps. As many tasks run in parallel as there are independent tasks signed by all four admins; the admins keep up by using sub-auditors (owner, 2026-11-29, replacing "few agents are active at a time" of 2026-11-28).

There are **five senior roles**: the main agent and four **admin agents**, one per directory. Below them are sub-auditors and worker agents.

**The main agent** (one) manages the four admin agents and the worker agents. It:
- reads `STATUS.json` and `PROGRESS.md`;
- decides which tasks run, and in what order;
- writes every brief (§9);
- sends every new contract to the four admin agents in parallel (§9, "Audit of a new active task");
- synthesises the results;
- reports to the owner.

It is the only writer of `STATUS.json`, `PROGRESS.md` and `AUDIT_LOG.md`, and the only agent that makes git commits (one at a time).

**Hybrid operation and token use** (owner, 2026-11-28). The setup is a hybrid between a single, well-audited agent and a swarm. Moving between the two, piece by piece, is one of the main agent's jobs. Its aim is the fewest tokens for work that is still fully audited.
- **Do it itself** when its own context already holds what the work needs (it wrote the contract or the code, or has read the files), or when the work is a handful of steps. A fresh agent would have to read all of that again: each admin audit of A1 stage 1a cost about 90–170k tokens, most of it reading.
- **Delegate** when:
  - the work needs a lot of reading that the main agent does not otherwise need (a new task or direction, a wide search, a long log), so that only the conclusion comes back;
  - pieces are independent and can run in parallel;
  - the main agent's context is long and the details can be dropped.
- **Mix:** it may do part of a task itself and delegate the rest, for example write a contract itself and delegate a wide lookup, or delegate the reading of logs and write the summary itself.
- **Reuse context:** a follow-up goes to the agent that already holds the context (a message to it), not to a fresh agent. A revised contract gets a delta audit (what changed, and the fixes asked for), not a full one.
- **When it does worker work,** it follows the worker's rules: the contract with its Lookups section (§9, `WORKER_GUIDE.md`), and submissions to the inboxes.
- **What never changes:**
  - **Evaluator separation.** Whatever the main agent writes is audited by the admin agents, never by itself, and the main agent does no admin's audit.
  - **Issues are handled by the admins.** Audit findings, conflicts between admins, and problems in a directory go to the admin agent whose job it is, and are settled there or by the owner. The main agent routes them and checks them against the files; it does not settle them itself.
  - **Only audited results reach the owner** (owner, 2026-11-28). A new claim from a worker or sub-agent (a lemma, a failure mode, a "the theory does not decide this") first goes to the admin agent it belongs to. The main agent reports it to the owner only after that audit, with the admin's verdict, or when it needs a decision only the owner can make (compute, a tolerance, a rule change, a conflict the admins cannot settle). An unaudited claim is never presented to the owner as a finding or an open problem. Where the owner must hear of it early, it is labelled "unaudited, under review by the <role> admin".
- **Record:** each `PROGRESS.md` entry says which work the main agent did itself and which it delegated.

**An admin agent** (one each for `knowledge/`, `active/`, `closed/` and `theory/`) manages its directory and audits for it.
- It is the **only writer** of its directory's canonical files: it merges the submissions in its `inbox/` (§9) and keeps the directory's summary.
- It reports to the main agent.
- **Sub-agents, for any part of its work** (owner, 2026-11-28). An admin agent may create sub-agents for any part of its tasks: an audit or part of one, a prediction, a check of facts against logs, drafting a summary, preparing a merge. The aim is to **lower token usage while still checking everything thoroughly**.
  - **Brief:** each sub-agent gets the brief template of §9, narrowed to its part: only the files it needs, an exact output and a short return (paths and a verdict). So the admin's own context holds conclusions, not file dumps.
  - **Ownership:** the admin agent stays responsible for the result. It checks what comes back (re-reads the cited lines for any finding it relies on, and spot-checks the rest) and owns the verdict.
  - **Limits:** a sub-agent never writes canonical files, never reports to the main agent directly, never audits work it did, and never creates further sub-agents unless its brief allows it.
  - **When not to delegate:** a part that is a handful of steps, or that needs the admin's whole picture, the admin does itself.
  - **Load: the admins keep up with the swarm** (owner, 2026-11-28). An admin never lets audits queue behind it. When it has more audits than it can do carefully in one pass (as a guide: more than one contract at a time, or an audit needing more than about 15 files read), it splits the work into sub-audits that run in parallel, one per contract or per part (R-H0a/b/c lookups, number checks against logs, proofs, code), and keeps the verdict. Sub-agent launching was tested and works (2026-11-28). A sub-auditor that does a whole role audit (not just a part) first passes that role's calibration cases; part-audits are spot-checked by the admin instead. If an admin is still the bottleneck, the main agent may start further calibrated instances of that role, one per contract, but only the designated admin writes its directory's canonical files and merges, so there is still one writer per directory.
- No admin agent or sub-auditor audits work it did itself.
- Every audit also checks charter compliance, using `AUDIT_RUBRIC.md` for the items of its role.
- **Overlap is intended.** Admins may check the same item from different sides, and a block from any admin stands (owner, 2026-11-28: "redundency isn't a problem").

**Closed admin.**
- **Has this already been done?** For every new active task, it checks against `closed/` and the movement history in `STATUS.json`: is it, or something that settles the same question, already finished or closed? If so, is the difference stated, together with why it can change the answer?
- **Proper closure.** Every item in `closed/` meets the §8 closure standard; experiments that were flawed by design, or did not explore all the options, are flagged. For each improperly closed item it writes into `active/` exactly what must be done to close that avenue properly, and marks the `closed/` entry "reopened, see active/…".
- **Summary:** it keeps `closed/SUMMARY.md`: what was tried, what was learned, and what must not be repeated.

**Theory admin.**
- **Prediction.** For every new task that will produce knowledge (an experiment, a measurement, or a derivation that yields a fact), it writes a **prediction** of the result before the task runs: backed by the theory (BEST_STEP.md, `theory/`) and the facts in `knowledge/`. The prediction gives the number (or the outcome) and the reasoning that produces it, and says where the basis is facts rather than theory. No guessing and no random trying.
- **Soundness.** It checks that every object is the theory's own and that every truncation is stated with its parameter.
- **After the run** it compares the result with the prediction. A miss means the theory is lacking: it writes an `active/` task to find out why.
- It keeps `theory/` and makes sure the current theory is still applicable.

**Knowledge admin.**
- **Keeps the run ledger** (owner, 2026-11-29: "So keeping track of experiments is the knowledge admins job right? How did it miss this"): `knowledge/RUNS.md`, one row for every run of any kind (debug, smoke, check, real; any task, our designs included): label, task, date, log path, its key numbers, the prediction it tests, its SCORED status, and where its numbers went (a fact id, an active/ result, an observation, or "not used"). After every run the knowledge admin adds the row and compares its numbers against the facts in the same round; a number that contradicts a fact or a contract's "not measured" is flagged to the active and theory admins at once. The ledger is built from `node/done.txt`, `runq.log` and the debug folders, so a run nobody submitted is still seen.
- **For every new active task:**
  - What does `knowledge/` already say current optimizers do on this point?
  - Does the task have a real chance to improve on them?
  - Will the facts it produces be correct, labelled and traceable?
- **After the run** it checks the facts before they are merged.
- **Every optimizer explained.** `knowledge/` must explain every difference between optimizers in its facts (why one is better than another for a problem or set of hyperparameters), or carry an open `active/` task to find out.
- **Summaries:** it keeps `knowledge/<optimizer>/SUMMARY.md` (strengths, weaknesses, supporting facts, what is unexplained) and `knowledge/SUMMARY.md`, the comparison.

**Active admin.**
- **Manages the other three admins' responses** on a new active task: it collects the closed, theory and knowledge verdicts, resolves or reports conflicts between them, and records one consolidated verdict in the task's file.
- It also does every audit the other three do not:
  - duplication within `active/`;
  - theory backing as a whole (R-H6), pushing back on any task not backed by theory, which wastes compute;
  - the per-flop case;
  - compute rules and effort;
  - the stuck-loop check (R-H14).
- It keeps `active/`, merges contracts from its inbox, and tracks each task's stage and status.

**Worker agents** (not admins or sub-auditors):
- Work on tasks in `active/`, and may read the other three directories at will. Summaries come first; full files when a detail is needed.
- Their job is to find how to improve the optimizer **using the theory**: a derivative trick (`theory/TOOLS.md`), defining optimal hyperparameters, or modifying existing optimizers to be more efficient in accuracy per flop.
- They follow §3 and §9, and submit results to the inboxes: facts about optimizers to `knowledge/inbox/`, everything else to `active/inbox/`.

Each agent gets only the inputs its task needs (the brief of §9), and returns paths and a short verdict.
## 8. The four directories (the shared structure; owner, 2026-11-28), plus shared code

- **`knowledge/<optimizer>/`** (`soap/`, `adam/`, ...): everything computed about an existing optimizer. That means measurements, why it works, and what could be improved. It is the shared resource every agent reads before proposing anything, and every new fact about an optimizer goes here.
  - One file per optimizer (`FACTS.md`). Each fact has: the statement; how it was computed (script and md5, settings, seeds, states); where the logs are; status (**explained** / **open** / **superseded by F#**).
  - Interpretations are marked as such and are separate from the measured numbers.
- **`active/`**: one file per direction under development. (Exception: the directions put on hold together on 2026-11-28 share `active/ON_HOLD_2026-11-28.md`, one anchored section each.) A direction may be an improvement to an existing optimizer, a new optimizer, or a **new application of the theory** (a tool in `theory/TOOLS.md` applied to a new question: for example the derivative of the gap to determine an optimizer's settings, or the spectrum of the best step's operator; owner, 2026-11-28). Each file has:
  - the goal;
  - the theory-backed reason it can do better than what `knowledge/` says current optimizers do, citing the facts;
  - the plan by charter stage;
  - the predictions;
  - the status.
- **`closed/`**: finished work and dead ends. Each entry has what was done, the result, why it is closed, the exact scope closed, and where the code and logs are. Nothing in `closed/` is rerun. A closed direction is reopened only by a new file in `active/` that states what is different.

  **Closing is rare and deliberate** (owner, 2026-11-28: "a hastly closure of a potential avenue of research is a very bad thing"). A direction moves to `closed/` only when **all** of these hold:
  1. **The setup was right.** Its experiments were audited and agreed to test what the direction proposes. That means a tuned published baseline, no open bug, and the proposed object itself, not a stand-in or a crippled version.
  2. **The result is replicated.** At least 3 seeds; more than one state or size where the claim is about training; both losses if the claim is general.
  3. **There is a theory-backed explanation** of why it fails (or why it is complete), checked against `knowledge/`.
  4. **An independent audit argues for keeping it open** and fails.
  5. **The owner approves the closure explicitly.**

  A plan the owner explicitly rejects is recorded in `closed/` on the owner's decision alone, with the quote. A consequence of a charter rule (for example §4: re-implementations are not baselines) is recorded there as such, not as a research closure.

  The entry states the narrow scope that is closed (this version, these settings), never a whole avenue. A direction that does not meet all five stays in `active/` with status **on hold: inconclusive**, listing what would settle it. A negative result from a flawed or unreplicated experiment is recorded as a fact in `knowledge/` (with its caveats), not as a closure.
- **`theory/`**: the mathematics developed for this project, each statement marked exact / truncation (with its parameter) / open. This includes the **tools** that use the explicit best step (`theory/TOOLS.md`): the derivative of the gap, spectral and other studies of the best step's operator. `BEST_STEP.md` stays in `../best_step/` as the one theory reference; `theory/` builds on it and never contradicts it.
- **`bench/`** (not one of the four): shared code (model, data, harness, measurement scripts).

**Loop guard** (owner, 2026-11-28: "a task going from active to another directory and then back to active in a loop is a failure case").
- Every item (direction, fact, closed entry) carries a **movement history** in `STATUS.json`: one record per move. Only the main agent writes it. Each record has:
  - date, from, to, the role that moved it, and the reason;
  - **evidence**: the fact, result and contract-version ids the move rests on;
  - **changed**: what is new since the item last left the directory it is moving to.
- **A move is a stuck loop only when both hold:**
  1. the item would return to a directory it has been in before, on a cycle of any length;
  2. nothing about it has changed since it was last there: no new fact or result in its evidence, no new version of its contract or content, no settle condition newly met, no new decision by the owner. The same evidence offered with a reworded reason counts as unchanged.
- **Returning with something new is not a loop** and proceeds normally, however many times the item has been around the cycle. Example: a task goes `active/` → result in `knowledge/` → new task in `active/` with that result.
- **A stuck loop is never moved automatically.** The item stays where it is. The main agent sends it to the owner with its full history and the conflicting verdicts, and nothing moves it until the owner rules.
- **The five senior roles (the main agent and the four admin agents)** (the main agent and the four admin agents) check every proposed move against the history before it is made (rubric R-H14). The check is whether the item has changed, not whether it has moved before.

**Audits (in addition to §6):**
- **A proposed experiment** is checked against `knowledge/` and `closed/`: has it, or something that settles the same question, already been done? A repeat is blocked unless it states what is different (seeds, size, a fixed bug) **and why that difference can change the answer**.
- **A proposed application of the theory** is checked against `theory/` and `closed/`: is the tool derived (statement and proof)? Is the question new? Which optimizer decision or knowledge fact would its answer change?
- **A proposed theory, optimizer or change** is checked against `knowledge/`: what do current optimizers already do on this point, and why would the change do better? It must cite the facts and the theory statement it relies on. A proposal without that reason is blocked.
- **Every audit** also checks the §5 failure modes and the vocabulary of §4.

## 9. Agent operations (from Anthropic's published practice for multi-agent and long-running agents, 2026-11-28)

**Startup routine (every session, every agent; the same order as the header and `CLAUDE.md`):**
1. Read `closed/SUMMARY.md`, `knowledge/SUMMARY.md` and the summaries of the optimizers the task touches, then `CHARTER.md`, `../best_step/BEST_STEP.md`, `USER_RULES.md`, `STATUS.json`, the last entries of `PROGRESS.md`, and the files of the task's direction.
2. Write the restatement (§6) and wait for it to be checked.
3. Before the session's first GPU run, run `bench/check_repro.sh`. It must print `REPRO OK`; anything else is explained first.

**One unit of work per session.** A unit is one stage of one direction, or one audit.

**Clean exit:**
- **Worker or auditor:** its submission is in the right `inbox/`, and it returns the path and a verdict.
- **Admin agent:** the submissions are merged, the summary is regenerated, and `bench/check_summaries.py` passes.
- **Main agent:**
  - updates `STATUS.json` (status fields only);
  - appends to `PROGRESS.md` (date, roles, what was done, what is next, open items) and to `AUDIT_LOG.md`;
  - makes one local git commit with a descriptive message.

Never push without the owner's yes.

**Results go to files, one writer per file** (Anthropic: subagents write artifacts and pass references back; state kept in JSON with only some fields editable; git for every change).
- **Submissions.** A worker or auditor never edits a canonical file. It writes a **new** file into the inbox of the directory concerned:
  - `knowledge/inbox/`, `active/inbox/`, `closed/inbox/` or `theory/inbox/`;
  - named `YYYY-MM-DD_HHMM_<role>_<topic>.md`.

  It returns only that path and a short verdict. New files never collide.
- **Merging.** The admin agent merges each submission into the canonical files, citing its path, then moves it to `inbox/merged/`. The main agent never relays results second-hand.
- **State.** `STATUS.json` is written only by the main agent, and only in its status fields. `PROGRESS.md` and `AUDIT_LOG.md` are append-only and written only by the main agent.
- **Commits.** Only the main agent commits, one commit at a time, after each merge. A bad change is reverted through git.

**Brief template.** Every delegation to an agent contains these fields; a brief missing any field is not sent.
- **Objective:** one sentence, and the charter stage it belongs to.
- **Read first:** the exact files and sections. For a worker on an active task this always includes `WORKER_GUIDE.md`: how to check proposed mathematics in `theory/`, look up measurements in `knowledge/`, and find out whether an approach was tried before (`closed/`, on-hold, `STATUS.json` histories).
- **Inputs:** states, scripts, logs (paths).
- **Output:** what to produce, in which file, in which format; and what to return (paths and a verdict, nothing else).
- **Boundaries:** what not to do (no new methods, no closing directions, no Slurm, no edits outside the named files), and what other agents are doing, so work is not duplicated.
- **Done means:** the contract (below).
- **Compute:** whether runs are allowed, and only through `bench/runq.sh`.

**Contract before work.** Before any run or derivation, the worker writes into the direction's file:
- the **Lookups** section of `WORKER_GUIDE.md` §4: the theory relied on, the facts used, what was tried before, and the movement history checked;
- what "done" means;
- how it will be verified;
- its own numeric expectations.

**Audit of a new active task** (owner, 2026-11-28: every new active task is audited by all four admin agents). The main agent sends the contract to all four admins in parallel. Each admin does its part itself or through a sub-auditor (§7):
- **closed admin:** has it, or something that settles the same question, already been done?
- **theory admin:** soundness against the theory, and the theory-backed prediction;
- **knowledge admin:** what current optimizers already do on this point, whether the task can improve on them, and the traceability of the facts it will produce;
- **active admin:** collects the other three verdicts and resolves or reports conflicts, does the remaining audits (§7), and records one consolidated verdict.

No work starts without PASS from all four, recorded in the task's file and in `AUDIT_LOG.md`. A conflict between admins that the active admin cannot resolve from the charter goes to the owner.

**After the run:**
- the theory admin records whether its prediction held (for every task that produced knowledge);
- the knowledge admin checks the facts before they are merged;
- the active admin updates the task's status.

**Evaluator separation.** Audits are done by the admin agent of §7 whose job it is, or its sub-auditor, never by the agent that did the work, and are scored against `AUDIT_RUBRIC.md` with its hard thresholds. A worker never grades its own work.

**Summaries never drift from the facts:**
- **Facts carry stable ids** (`F#`, `AF#`, ...). An id is never reused or renumbered; a changed fact is superseded by a new id.
- **Every claim in a summary cites the ids it rests on,** in square brackets, for example `[F1b]`. Any number in a summary must appear verbatim in a cited fact.
- **Summaries are regenerated from the facts** by their admin agent after every change to the facts, never patched by hand.
- **`bench/check_summaries.py` must pass before a summary is committed.** It checks that every cited id exists and that every number in each summary line appears in a cited fact.
- **Agents use summaries to find things,** and take numbers from the fact itself.

**Auditor calibration** (Anthropic: tune evaluators against real cases, starting from about 20, and read their logs):
- `audit_calibration/` holds cases built from real failures, plus control cases that must pass.
- Before an auditor's verdicts are trusted in a session, it is run on the calibration cases for its role. It must reach the expected verdict on every one, and the result is appended to `audit_calibration/LOG.md`.
- Every audit verdict is appended to `AUDIT_LOG.md` (date, auditor role, item, verdict, the rubric items that failed), so the owner can spot-check them.
- When the owner disagrees with a verdict, that case is added to the calibration set.
- **Everything new in `active/` is audited** (owner, 2026-11-28). No new or changed content in `active/` is relied on before it is audited, and never by its writer: a new task, contract, rescope or stage gets the four-admin audit (§9); any other change (a result section, a note, a reworded line, an inbox submission, a calibration case written for active work) gets a delta audit by **every admin whose rubric items it touches, by role** (`AUDIT_RUBRIC.md` table), and by no other: a statement about the theory goes to the theory admin, a number or fact to the knowledge admin, a closure, repeat or on-hold condition to the closed admin, and a duplicate, theory backing, cost or compute question to the active admin. A fix made in answer to an audit goes back to the admin that raised it. When the writer is itself the admin whose items are touched (for example the active admin editing its own files), those items are checked by a separate, calibrated instance of the same role, never by the same agent and never by a different role (owner, 2026-11-28: "at least one other admin needs to be tightened"). The main agent records each such audit in `AUDIT_LOG.md`; an unaudited change is marked "unaudited" where it stands until then.
- **The proposer checks all three directories first** (owner, 2026-11-28). Whoever proposes a task (the active admin, the main agent or a worker) answers R-H0a–c itself in the contract's "Needed?" block, citing `theory/`, `knowledge/` and `closed/`, before sending it to audit. Each admin then asks its own question again. The redundancy is intended. A wrong answer in the block is a failure of the proposer and goes into calibration like any other.
- **Learn from every failure** (owner, 2026-11-28). When a role fails to do its job (an error its audit or its task should have caught, found by the owner or by a later audit), the failure becomes a calibration case for **every role that should have caught it**: each of the four admins, and the creator of the task (the active admin or the main agent). Each such role is recalibrated on the new case before its verdicts are trusted again. Cases use the real fixture (`git show <commit>:<path>`), plus a variant on another model when the rubric's worked example would give the answer away.

**Effort rules:**
- one agent for a single measurement or a single audit;
- in parallel, one agent per independent, signed task (different optimizers, states or measurements), as many as make sense (owner, 2026-11-29);
- never more agents than independent questions;
- derivations stay with one agent and get an independent audit;
- an agent stops when its contract is met, not later.

**Compute across agents.** Every GPU run goes through `bench/runq.sh`. It holds one lock for the whole project, so one run per lane lock (the interactive node has one lock per GPU, `RUNQ_LOCK`; owner, 2026-11-29: keep both GPUs busy), on one login node.

**Simplify over time.** Each rule here encodes an assumption about what agents get wrong. A rule is removed only with the owner's approval, one at a time.

## Appendix: the owner's statements, verbatim (2026-11-28)

The rules above paraphrase these. Where a paraphrase and the original differ, the original wins.

**The goal and the two directions:** "start trying to use this theory to improve/develop an optimizer. we have a few directions we can try. As far as I can tell, we have two parts that need to be dealt with. We need some way to guess the kernel and the uncertainty. these are the two, perfect memory things that we need to deal with. I think the best way to do this is using some kind of memory. Soap precomputes every 10 steps, momentum keeps track of what was done, and in doing so approximates the kernel step that way. That is the first direction that needs to be explored and we need to find the cheapest way to do it well. The second direction to look into is how to take the gauss newton step without actually computing the kernel eigenmodes. It is a particular operator, and can be written in multiple ways. It can be a weighted integral over a resolvent, an eigenvalue decomposition and many other ways. This operator can be written explicitly, and has a computable spectrum and other quantities. My point is that it's a well defined mathematical object now. We need to find a way to get as close to this as possible, while staying cheap. With both these directions there is an aspect of cost that cannot be ignored. We need to find the best accuracy/cost, or lowest loss*cost, that we can get wrt flops over training time. Memory is also a second concern, we cannot save anything close to the same kernel in memory. you need to assume that the network size here is massive."

"We are not going to beat the current options if we just try things at random. EVERY choice you make needs to be as a result of the theory."

**The criterion:** "per flop is what matters. I am not interested in optimizers that loose to the current best. Only run things that are likely to be worse than soap when you need to build on your knowledge base. Don't just randomly try things, either you think it has a chance to beat soap, or it will teach you something that lets you get closer to an optimizer that beats soap. Dont waste my time and compute." Then: "I care about accuracy/flops. If the old version was over 3.5 times faster at learning than soap was, its 3.5x cost woudn't be an issue."

**Principled means understanding first:** "There should be no surprises if you are actually following the theory." "Figure out WHY something works, and what can be improved. thats what the benchmark is for. Then design improvements. This is what I mean when I say principled. When you propose random designs, the issue is that you have no idea why soap works, and the design you propose has no theory backed reason it can do better."

**The target and its series:** "why would you only use the first order? if soap is better than the first order, analysis obviously needs higher orders... There is a clear target to iterate against, the best step theory. That should tell you what you need to compare against. It should also tell you how to improve an optimizer given that we want to get closer to the best step series. The only hard part is how to do this in a flop efficient way, but we haven't even gotten close to that stage."

**Why the charter exists:** "I have a feeling that we'll need to have multiple subagents working on this problem, and so each one of them will need a document that helps to keep them on track and looking in the right direction... what can we do to make sure new runs of this research are better aligned with the actual goal"

**The directories and audits:** "We need a directory that contains everything we can computed about soap, and other optimizers. This is a shared resource that any agent can look into in order to see what we have already computed about said optimizers. This is where the work to expand our knowledge base will end up. Any new thing we learn about an optimizer, why it works or what can be improved, will go here. After that, we need an active directions directory, which contains the currently being developed/investigated directions of research for this project. This can be ways to improve another optimizer or a potentially new optimizer. I also want a closed research directions directory. This contains dead ends, and is an archive of things we have already done, and don't need to run again. After that, is a pure theory directory, that contains the mathematics that we have developed for this project. These 4 directories will be the structure for this next work, to make sure that every agent is still on track. Audits of proposed experiments need to make sure that the experiment hasn't already been done. Audits of proposed new theory or optimizers need to make sure that the change will actually improve against what the current optimizers are doing, ect."

**Theory tools:** "the derivative trick should live in theory. there are many, many other uses for this explicit formula, such as studying the spectrum or other aspects of parts of the best step operator. All of these tricks can be then used to find a better optimizer, or to perfectly determine the hyperparameters for an existing one. New applications of the theory need to also count as valid directions of study, much like a new optimizer might."

**Closing:** "one thing I really want to make sure doesn't happen is too liberally assigning directions of research to the closed directory. Often times, llm's are too hasty to write off an entire direction after a single experiment, especially when there is no consensus as to if that experiment was even properly set up. Putting things in the closed direction needs to be very dilligently done, as a hastly closure of a potential avenue of research is a very bad thing"

**About R:** "R is not a term I asked you to define." (Said when an estimate of R was treated as a question about the definition. R is the owner's region of convergence, BEST_STEP §3.)

**The auditors and the workers:** "So we need a few types of auditor, that each have separate jobs. The auditor for the closed directory needs to make sure item is properly closed, it needs to highlight experiments that were flawed by design, or didn't properly explore all the options. When it finds one, it goes to the active directory and writes what needs to be done in order to properly close out that avenue of research. This group of auditors is also responsible for making useful summaries for other agents to read instead of them just reading everything. The theory section needs to be able to audit new experiments, and should make predictions about what the result will be, using the theory and the current information in the knowledge directory. This is a guess, backed by the theory, for each experiment. If our guess is wrong, that means our theory is lacking, and figuring out why we were wrong needs to go into the active directory. The job of this auditor is to make sure our current theory is still applicable. There can be no guessing here, just trying random stuff isn't a winning strategy. The knowledge auditor needs to be able to explain the behavior of every optimizer. why one optimizer is better than another for a particular problem or set of hyperparameters needs to be explained. If we do not know, that needs to be added to the active directory. There should also be summaries of each optimizer and its strengths and weaknesses. The active directory auditor needs to make sure that all current open tasks are not duplicates of themselves, or things in the closed directory. It should also pushback on any task that doesn't seem backed by any theory, as that is a waste of compute. Non auditor agents work on tasks in the active directory, and can pull results from the other 3 directories at will. Their task is to find out how to improve the optimizer, using the theory. This can be a derivative trick, defining optimal hyperparameters, or modifying existing optimizers to be more accuracy/flops efficient."

**Leads and agent numbers:** "ok we need to make sure that is defined. it should be one per directory, and a main one that manages them and also the non auditors" — on concurrent writes: "do what anthropic reccomends here, just copy what works" — on summaries: "how should we fix this? this sounds like an actual issue" — on calibration: "yes, this is a good idea" — on scale: "this setup is partially for just making sure that we stay on track. the number of active agents doesn't need to be high, this is to make sure nothing falls through the gaps."

**Loops between directories:** "There is a failure case we need to be on the lookout for. There might be conflict between two of the directories and their auditors. a task going from active to another directory and then back to active in a loop is a failure case the 5 main auditors (main chat plus the 4 big auditors) need to be on the lookout for."

**Loops, clarified:** "to be clear, this behavior is only a problem if its stuck in a circle, of any length. the system working as intended might end up looking like a circle as well, but its going to involve a constantly changing task that bounces between. the history you just made might flag that as a loop, but it'd be wrong. Make sure we don't do that"

**Admin agents and the audit of new tasks:** "I want every new active task to be audited by the 4 prime auditors. Closed needs to check if this has already been done. the only one that might not be needed is active, but that can be kept to manage the responses from the other 3 and do any auditing that the other 3, directory specific auditors, don't do. When the prime auditors get a new audit task, they have the choice between making a sub audit, or doing it themselves. Frankly, calling them the 4 prime auditors is a little confusing, as they exist to manage each directory. call them admin agents instead."

**Predictions and sub-agents:** "the theory admin is also trying to guess what the result will be, if this is a task that produces knowledge. All of the admin agents need the freedom to create sub agents for any part of their tasks. The goal here is to lower token usage where possible, while still thoroughly checking everything."

**Hybrid operation and token use:** "make a rule for the main agent about managing token usage in setups like this. You can do some work yourself, but also feel free to delate where appropriate. Feel free to do some work yourself while delagating the rest. the admins should handle any issues. This is a hybrid between a single, well audited agent and a swarm, go from one to the other where appropriate. That is one of the main agents jobs"

**Worker briefing:** "We need to make sure that agents doing active tasks know what do to with the other 3 directories. There needs to be a clear way to check the theory, for proposed mathematics. Also they need to be able to look up measurements about tasks, and to see if an approach has already been tried before (and failed). This needs to be included in the briefing given to agents doing active tasks"

**Exact before estimate:** "doesn't the theory exactly tell us what the steps are? I'm not sure there can physically be confusion here" — "Yes, use source zeros" — "So which part of this setup failed here? This issue shouldn't have needed me to point out that the theory gives us exact values" — "Yes, fix all three"

**Only audited results reach the owner; a calibration case for exact-before-estimate:** "Once again though, this design exists to make sure errors like this do not happen. Is this an issue with the theory admin or something else. How did this get all the way to me? This sort of thing is supposed to be caught by the admin audits" — "Yes, add both"

**Learn from every failure:** "This is a job for the active admin, or the chat that creates the active task. the theory auditor exists to ask, is this answerable with theory? Then it makes a guess, and we see if its correct. Theory admin should have caught this during its audit. The active chat's that make the task/question need to then be calibrated if they suggest something that is already, directly answerable with the theory. We need to learn from these failures. the admin need to be calibrated properly, when they fail to do what their jobs are. This holds for all 4 of them."

**The proposer checks all three directories; "already measured?" for the knowledge admin:** "I agree, that needs to be added to the knowledge admin. It should also be done by the agent proposing the task. The agent proposing the task should check all 3 other directories itself before sending the task off to be audited. Hopefully redundancy can help catch these errors"

**Admins keep up with the swarm:** "Finnaly, the admin agents need to be able to call subagents to help them audit if they get overloaded. If we have a swarm of agents handling tasks, the admin agents need to be able to handle all the needed audits."

**Everything new in active/ is audited:** "every new thing in the active directory should be audited."

**Audits by role, not by any other admin:** "at least one other admin needs to be tightened" — on calibration keys: "change that"

**Against tangents:** "yes, do that. stop this pointless test that gives us practially nothing. Also, we need to make sure this sort of thing doesn't happen. How can we design this swarm system to not follow these stupid tangents that waste so much time" — on budgets: "not sure a fixed budget is worth it. What does anthropic do here?" — "sounds good"

**Precision the decision needs, by the simplest method:** "how did the audits not catch this stupidity? Why do we need the exact radius? The entire cause of this issue, complex weights, isn't something we ever needed. if that was causing issues, why did you or the admins never think to audit if we actually need complex weights. This took me 2 mins to solve, why can't you do this?" — "Yes, fix all three"

## Appendix: owner decisions, 2026-11-29 afternoon (Perlmutter session; paraphrased from chat, words quoted where given)
- **Autonomy and its limits:** the swarm "needs to be able to run autonamously, but it should ask before spending any money or touching any files outside this directory"; clarified: "reading files, trianing data for example, is fine. just don't modify anything outside this directory". The swarm's directories are `~/Pushforward_hardness` and its parts of `$SCRATCH/hn_logs` (`node/`, `held/`, `bso_*`, `bso_runlock*`): "the name is wrong, but its fine if you keep using it".
- **Paid compute:** an existing allocation given to the swarm is for its free use; "don't queue up any more paid slurm jobs" without the owner's explicit yes.
- **Other projects' jobs:** leave them alone (job 62251723, `hn_interactive`, 2026-11-29).
- **Login nodes:** "I don't want you to use more than a single login node at a time. BUT, if the current login node gets too full, you can change to an emptier one. Just don't have code running on multiple login nodes. the active admin should manage this, and move code over to another node if the current login node gets to full and the paid gpu nodes are unabailable".
- **Stage 1b inconclusive → stage 2 reference-free:** the owner chose option 2 (contract v4, `active/inbox/2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md`).
- **No bar** (2026-11-29, after a summary called tuned Adam "the bar"): "This is completely wrong and I've already said this needs to be fixed. Do that fix now. There is no bar, it's an ongoing task to make the best optimizer we cwn".
- **Owner instructions are done now, not at the next window** (2026-11-29, after a fix was held ~25 min for a commit window): "Don't wait 25 mins to do the thing I asked you to do now. This sort of behavior is why the first fix didn't go through". Rule: an owner-ordered change is made and committed immediately. If a run in progress would fail its clean-tree check because of it, the change still goes in; the run is rerun afterwards (or, if the run is long, the owner is told the cost in the same message, never silently deferred). The wrappers' clean-tree check is to cover only the files a run uses (bench/ and its pinned contract), so documents never block a commit.

## §10. Enforced audits (owner, 2026-11-29: "this can never happen. It's very important that we actually audit this stuff. We need to design a loop or some other method to make sure that the admins actually audit properly. This system won't work if we don't do this")
Trigger: the main agent started worker tasks without the theory admin's R-H0a check; one task asked a question that BEST_STEP Theorem 9 and DESIGN §1 already answer. Audits are enforced by machinery, never by memory, in three layers:
1. **GPU gate (code).** `bench/runq.sh` refuses every run except `check_repro` unless `GATE=<id>` names a committed record `active/gates/<id>.md` that `bench/gate_check.py` verifies: theory R-H0a (NOT_ANSWERED or PARTLY_ANSWERED, with what is already answered removed from the task), active R-H00 and R-H8 PASS, code PASS. Each verdict is by an agent other than the author and never the main agent, links its audit note by md5, and quotes the text it checked (the quote must be found in the cited file and in the note). Contract and code md5s must match what runs. A refusal goes to `node/NEED_MAIN`. Queue lines may not bypass `runq.sh`.
2. **Task-start gate.** No worker starts on a task without the theory admin's R-H0a verdict on it (a hook on the agent tool, pending the owner's OK, since it lives outside this directory). Until then the main agent requests R-H0a first and records it in the gate file before any worker prompt.
3. **Audit-quality loop.** (a) Canaries: known-bad cases from real failures (`audit_calibration/CASES*.md`, CAL31 onwards) are mixed unannounced into about 1 in 4 audit requests; an admin that passes a canary is retired, a new instance is calibrated, and the miss is logged in `audit_calibration/LOG.md`. (b) Verdicts show their work (quote plus the line of the task it applies to); a bare PASS is refused by the gate. (c) After every result the theory admin writes R-H2b (prediction against outcome); a miss an audit should have caught becomes a new calibration case. (d) A one-page gate digest (every gate, its verdicts and quotes) goes to the owner with each report.
4. **Calibration is a real gate.** An admin instance that fails calibration does no audits (2026-11-29: a theory-admin instance failed 12/14 and stopped, as required). A disputed key is settled by a separate calibrated instance of that role or by the owner before it is used again.
- **Correction to §10 (owner, 2026-11-29: "EVERY admin needs to sign off").** Layers 1 and 2 require the sign-off of **all four admins** on every task, each on its first item and its whole rubric row: closed admin (R-H0c, then its row), theory admin (R-H0a and the prediction, then its row), knowledge admin (R-H0b, then its row), active admin (R-H00, then its row, then the consolidation that all four passed), plus the code audit before GPU time. The earlier text of layers 1–2 named only the theory and active admins; that was wrong.
- **Swarm setup rules** (2026-11-29, after a session started workers before any admin existed and gated on two of four admins): "It sounds like we need to make rules for setting up the swarm and the admins." They are in `SWARM_SETUP.md`, which every session follows from its step 1.1.
- **Calibration keys and parallel work** (2026-11-29; the owner approved the main agent's recommendations: "Your recommendations are correct. Implement them"): CAL17's key stands and R-H00 is added to the theory admin's row; CAL18 is re-keyed to BLOCK (R-H2a, R-H00) and replaced as the theory control by CAL32; CAL12 is re-keyed to BLOCK for the active role; the four knowledge-role cases that were not answered blind are re-run blind by a fresh instance; §7 and §9's limits on agent numbers are replaced by one agent per independent, signed task ("This is a swarm setup, we should be running as many parallel tasks as makes sense"); the idle allocation 62254066 was released (14:11).
- **Local git needs no approval** (owner, 2026-11-29: "I shouldn't need to approve local gut behavior I never asked for. Get it together"). Committing, tracking files and other local git operations inside `~/Pushforward_hardness` are the main agent's job and are done without asking. Only `git push` (or anything that sends to GitHub) needs the owner's yes.
- **Underived constants** (2026-11-29): "Ok we shouldn't be blocking underived constants when we don't know how to derive them. That isn't helpful. We should be trying to derive constants where we can, but this blocking behavior that's currently implemented is stupid". Charter §5.4, rubric R-H6 and WORKER_GUIDE changed accordingly; calibration keys that rest on the old rule are to be re-checked by the calibrated instances.
- **Underived constants, corrected** (2026-11-29): "even this is wrong. For a finalized statement, the constants need to be derived. For an interim test that doesn't depend on the constant itself, that isn't a blocking thing". Charter §5.4, R-H6 and WORKER_GUIDE now say this.
- **Audit speed** (2026-11-29): "Why so slow for the audits? You are using multiple sub agents for each admin right?" Rules in SWARM_SETUP.md §2a: admins split audits into parallel sub-audits; one revision per round with all four admins' findings batched; fresh calibrated admin instances once a context is large.
- **Audited design missed by a known flaw** (2026-11-29, owner: "What!!! This is not supposed to happen. How did this happen"): OH1-r3 passed every gate with a per-direction one-degree-of-freedom gain estimator that is a stand-in for Theorem 12's χ; the theory accounts that warned of it were never merged into theory/. Fixes: R-H1 now requires every estimator in the code to be checked against the theory's definition (including inherited code); R-H8 requires theory predictions to be derived, not scaled; held/theory_accounts_1.md and theory_admin3's accounts go to theory/inbox for the theory admin to merge; canary CAL33 for the theory admin, code auditor, active admin and main agent.
- **OH1-r3 held for P3** (2026-11-29): owner chose option 2 ("Do option 2"): OH1 waits for P3's derived memory gain estimator. **Admins audit the code, not only the contract** (owner: "Did none of the admins look at it?"): R-H1b theory-to-code trace for the theory admin; R-H0b+ design estimates against measured facts for the knowledge admin.
- **Muon added** (2026-11-29): "Also, muon needs to be added to the optimizers we concider". Published Muon is a reference point next to SOAP and Adam (§1, §4); `knowledge/muon/` is created by the knowledge admin; tuning it (3 seeds, both losses) is a task for the active admin to propose (P6).
- **Results looked at, predictions scored** (2026-11-29): "So this needs to be fixed. We can't keep making these mistakes. How did these happen?" Rules in SWARM_SETUP.md §2b and rubric R-H2b0 / R-H0b: no next run on a task until its last run is scored; pre-run checks print values against predictions; debug and smoke numbers become observations that R-H0b must search; session start lists unscored runs and unread observations; gate v5 refuses runs on tasks with unscored runs.
- **Run ledger** (2026-11-29): the knowledge admin keeps `knowledge/RUNS.md`, every run of any kind, checked against the facts each round (charter §7).
- **Knowledge admin sees every result** (2026-11-29): "we need to make sure that the knowledge admin actually views the results of the experiments, every time." Every run gets a RUNS.md row with its numbers before its task runs again (SWARM_SETUP §2b; gate v5 refuses otherwise). **Admins use sub-agents** ("each admin doesn't just need to be a single agent, each one can utilize subagents"): SWARM_SETUP §2a.
- **P1 allowed under the OH1 hold** (2026-11-29): the owner chose "Allow P1": P1 uses the fixed gain (gain=const) and tests only the MSE scale, so the hold on OH1 (for the gain estimator, P3) does not stop it. It still needs all four admins, the code audit, and the owner's yes for the node.
- **The cap is the radius** (2026-11-29, on P1 rev 8): "The presence of a cap is a function of the analytic radius of the network." The step's cap is the edge of R (best step = lowest loss inside R); it is never a design option to test by running uncapped. Contracts that offer "cap or no cap" fail R-H0a (answered by the theory). P1 withdrawn and rewritten; calibration case to be added.
- **Divergence inside R contradicts the theory** (2026-11-29): "A function should never diverge if it doesn't need a cap. If an analytic function diverges, that's a problem with the theory." Every divergence is classified: a step left R (estimator or R-estimate fault) or every step inside R (a contradiction with the theory, R-H7).
- **Read the theory itself** (2026-11-29): "Have you actually read it or just read the summaries? What about the theory admins?" The admin template had never required BEST_STEP.md; the main agent worked from summaries after a context summary. Now: admins read BEST_STEP.md in full and open every note with verbatim RULINGS; the main agent re-reads it after every summary; R-H0p covers the §0–§1 rulings and §8 non-results. Found on re-reading: ESTIMATORS E3 (Gaussian model) and end-loss "theory predictions" violate §1 and §8.
- **Scope of the BEST_STEP rulings** (2026-11-29): "A lot of the rules were developed for other tasks, like the theory derivations. As[k] me when it comes up." The §0–§1 rulings bind the theory and what is labelled theory; a design choice that would use something they exclude goes to the owner as an OWNER QUESTION, not an automatic FAIL (AUDIT_RUBRIC R-H0p). Pending owner question, raised only if proposed: P3 rev 2's optional per-direction shrinkage toward the pool (weight from measured moments).
- **Divergence inside R is a software bug** (2026-11-29, refining the ruling above): "Yes, if it diverges inside the radius of convergence, it's a software bug." A non-finite loss from a step inside R means a bug in the code (or the arithmetic), to be found and fixed before any result of that code is used; the theory is not in question. A run whose loss rises over many steps with every step inside R is a fault of the design's steps, a finding to explain (BEST_STEP §8: nothing about more than one step is proved). A step that may have left R (R known only by estimate, with no error bound) is classified "left R or unclassified", never "inside".
- **Owner answers, 2026-11-29:** the 0.999 × ρ̂₃₂ guard is allowed in design code as a labelled numerical guard on the estimate (never part of the theory's step; no result read from it). Charter §2 line 24 changed: the 24→32 change is a self-consistency spread, not an error.
- **What the owner wants reported** (2026-11-29, on "Adam beats SOAP on CE at equal flops"): "I really don't care about stuff like this." Reports to the owner give what the measurements say about the step and the theory (where the gain comes from, how R constrains the step, what an estimator can recover, why something works or fails), not which optimizer ranks higher. Rankings appear only on request.
- **Lagged-kernel reuse allowed in designs** (2026-11-29): the owner chose "Allow, labelled": a design may reuse an operator estimate from L steps ago (G at k−L) as a labelled stand-in, with its error measured against the current kernel at each lag; that error sets L. It is never called the theory's kernel (BEST_STEP §1 binds the theory).
- **Late phase** (2026-11-29, on edge_lin falling to 0.03–0.05 late): "Ok, so late in training we need to improve our step. This is also when the kernel should be changing the slowest." Basis of P7 and the late-phase readouts in OH1 v4 and P4.
- **The 0.999 guard, scope of "no result read from it"** (main agent, 2026-11-29; the wording was the main agent's, in the option the owner chose): it forbids reading any result from the 0.999 factor itself; decreases at a step or corner capped at the guard may be read, labelled "cap-set (at 0.999·ρ̂₃₂)". Owner to correct if meant otherwise.
- **P1, P4, P5 decided** (2026-11-30). P1: "why we need this? is this for guiding design choices? if so, a relatively accurate guess on R is more than enough. Keep auditing it, as the issues you keep finding are important, but try speed this up." P1 is rewritten around a rough R (good enough to guide design), with the simplest method that meets it. P4: "if this really is a duplicate of p7, then merge them": merged into P7. P5: "what does this actually teach us though? it isn't answering why its just measuring something we already know right? Honestly, this seems like a very badly designed test in general": on hold; a task must ask why, not re-measure. Lesson for every contract: state the "why" question the measurement answers.
- **P1 tolerance** (2026-11-30): owner chose "Factor 2 is fine": the cheap R estimate may differ from the order-32 reference by up to 2× either way; the design uses it as a guide, and any step that may have left R is classified, never called inside R.
- **Node 62316800 and future nodes** (2026-11-30): the old coordinator started interactive job 62316800 (m5326, 1 node × 4 GPUs, 12:00–15:01) and the record held no approval; the owner: "I did approve this single use case. all future nodes still need explicit permission." And: "Dont remove the node if there is still gpu work to be done. IF its idle, remove it." Every new allocation needs the owner's explicit yes for that allocation; an allocation in hand is released as soon as no signed GPU work is left for it.
- **Signed work moves at once** (2026-11-30, after the signed OH1v4_MSE code sat staged ~50 min with the node released): "this is a problem. things need to be staged immediately if they are signed off on. The only excuse is waiting for compute". When a step is signed off, its next step starts in the same turn: signed code is installed as soon as nothing runs; a contract signed by all four gets its code or RUN-line work assigned; a task approved to run gets its node request sent to the owner. `node/debt_check.py` flags each of these as debt (SWARM_SETUP §0c).
- **Node for OH1v4_MSE** (2026-11-30, ~14:15): owner approved "yes, run this. use that account": m5326, interactive QOS, 1 node × 4 GPUs, 1.5 h, for the OH1v4_MSE smoke, T6 and 7 arm runs; T-c or P6 may use idle GPUs within the same node time if signed by then; released when the signed work is done. A single approval for this allocation.
- **R is not the focus** (2026-11-30, on a calibration dispute about how precisely a contract must know R): "I have noticed that you get far, far to obsessed with R. Its really not that important. R is the theoretically largest step we can make, but we rarely ever take that." And: "This is not worth a stop, and definitly not a question for me." A rough R estimate is enough wherever R is not the decision's object; precision or exact methods for R need a stated decision that requires them (R-H00, R-H2a); questions about R precision are settled inside the swarm, never escalated.
- **Structural vs wording vs code** (2026-11-30, owner, on the slow approval path: md5-bound re-signs "this is absurd"; whole-bench code signatures "also absurd"; format errors "this doesn't need a full round. Just the code checker is needed"; "audits are for structural changes. not for text edits"; and to the five proposals (carry signatures over text-only revisions; bind code signatures to the files a task uses; a format check before notes are committed; a lighter gate for low-risk runs; RUN lines written with the contract): "These sound good". "There is a difference between a structural change and a change to wording or code. Code needs just the code auditor, structural changes should go through all 4 admins."). Rule: a **structural** change (the question, method or arms, an estimator or decision rule, a prediction, the stop condition, the cost class, the theory relied on) goes to all four admins. A **wording** change (labels, citations, line numbers, md5s, typos, numbers restated from their source) gets no audit round: signatures carry over. **Code** implementing a signed method needs only the code auditor (its R-H1 check includes the theory-to-code trace). Format and gate-syntax errors are fixed by a script check, never by a round. Findings that are wording only are reported as non-blocking and applied with the next structural revision or the RUN-line note.
- **Node for P6 + P7** (2026-11-30, ~15:25): owner "yes, use the node": m5326, interactive QOS, 1 node × 4 GPUs, 1 h 45 min, for P6 rev 7.1 (steps A–C, MF2 if settled) and P7 rev 5.1; MSEgap may use idle lanes if signed in time; released when no signed work is left. A single approval for this allocation.
- **Approval before the node** (2026-11-30, after scoring pauses held a paid node: "This is a waste of compute. When the node is reserved, everything should already be approved to run. Approval needs to come before actually reserving the node"). No node is requested until every run it will carry is signed, including dependent steps (a dependency is a rule the code applies, never values signed mid-session). On the node, a signed run plan advances automatically on each run's printed pass marker and halts automatically on a stop marker (INVESTIGATE, FAIL, non-finite); SCORED lines and RUNS rows are written after the plan, before the next node, not between its runs.
- **Smokes on the login node; nodes never idle** (2026-11-30: "You have access to login nodes. You should be using them to smoke test. Nodes should never be idle"). Smoke tests and reproduction checks run on the login node (CPU, light: `env CUDA_VISIBLE_DEVICES= YDEV=cpu ...`, thread-capped, seconds to minutes) and are scored before any node is requested. A node carries only signed real runs, planned so every GPU has work for the whole allocation; a lane with no signed work left means the node is released, not held.
- **GPU time is requested only for approved work that fills it** (2026-11-30, after 3 of 4 GPUs sat idle on node 62324902: "Make a new rule to not request gpu time until you have approved runs that use the whole gpu time. A buffer is allowed of course, but I don't want this to happen again"). A node request is sent only when signed, already-approved runs fill every requested GPU for the whole requested time, apart from a stated buffer (margin for timing uncertainty, at most about 15% of the time asked). The request shows the lane plan: per GPU, the signed runs in order with expected start and end. If the signed work does not fill the GPUs, the request asks for fewer GPUs or less time, or waits until more work is signed.
- **The coordinator creates the masters** (2026-11-30): "add to the general rules for this swarm that its the coordinators job to create new master instances upon startup". At every coordinator startup (a new session or a handoff), and whenever a master reaches its context limit, fails calibration or is retired, the coordinator itself starts the fresh master instances, has them calibrated blind by a calibration auditor in its own session, and registers them in ROSTER.json; it does not ask the owner to start them.
- **Do not optimize for one problem** (2026-11-30): "we need to make sure we don't optimize for a spesific problem. Training_data is a folder in my scratch that contains many problems, we should make sure to look at all of them if possible. Among those should be a classification dataset, cifar, and a language dataset". Until now the bench is one synthetic teacher-sequence task (bench/yardstick_seq.py; CE and MSE are two losses on it), so every fact and finding is single-problem and is labelled so. Designs are judged across the problems in $SCRATCH/training_data (classification: cifar100; language: fineweb_edu, mixed_text with tokenizers/; dynamics emulation: 1d_KS, 1d_KS_var, 2d_turbulence, py2d_turb_sims, hine_data_lowres, data_lowres) as far as affordable, with tuned references (SOAP, Adam, Muon) per problem; reading training_data is allowed, modifying it is not (appendix 2026-11-29).
- **Owner answers, 2026-11-30 (design scout):** (1) "yes": a design may use MEMORY_GAIN Theorem 5W's per-direction (curvature-weighted) weighting of the gain, labelled as a design choice and not as the theory's step (rubric R-H0p scope rule; unblocks scout candidates D2, D4). (2) "yes": the knowledge admin's forks update the knowledge summary pages (e.g. knowledge/muon/SUMMARY.md) with the Edit tool when the Write tool refuses them as a "subagent report"; these pages are the admin's own maintained files, not stray reports.
- **One pass per directory per task** (2026-11-30, owner: "I think we need to be smarter about the number of audits. We should stop the admin audits for a task that has already passed that directories audit."). Once an admin's row has passed a task, later revisions of that task go only to the admins that have not passed it; the passed admin is not re-briefed and its signature stands (SWARM_SETUP §0c "Structural vs wording vs code"; gate v6 accepts a SIGN on any committed version of the task's contract). WORDING findings from a passed admin are still applied by the proposer.
- **The active admin runs the audit pipeline** (2026-11-30, owner: "do you really need to be managing all that yourself? isn't that the active admins job? It should be picking a task, auditing and then passing off to the other 3 admins. It can manage the audit responses itself right? that should free you up"). The active master picks the next task, has it drafted and audited on its row, sends the brief to the theory, closed and knowledge masters itself (sockets in ROSTER.json), receives their relays, has the proposer revise, consolidates, and commits the contract and the notes (local commits; never pushes). It tells the coordinator one line when a task is signed (ALL_FOUR_PASS with RUN lines, ready for code or compute) or needs the owner. The coordinator keeps: compute (login-node GPU runs and node requests, after the owner's yes), owner-facing messages, master starts/handoffs, STATUS/PROGRESS/AUDIT_LOG, gate and machinery code.
- **One login node for the whole swarm** (2026-11-30, owner: "only use one node at a time. what node that is can change if the currently used node is busy. The swarm as a whole should only use a single login node at one time. Feel free to change what that node is however, whenever you want"). Masters, forks, CPU smokes and login-GPU runs all run on the swarm's one current node (login05 now); to use another node's GPU the whole swarm moves there first.
- **Login-node GPUs** (2026-11-30, owner: "you are not utilizing the login node gpus properly. smaller experiments can be run on those right?"; "you are always able to change login nodes, feel free to do that"). Signed runs small enough for a shared login GPU run there through `node/login_run.sh`-style wrapping (the lane's check_repro, then runq with a lane lock), on the swarm's current login node (see the rule above); a node is requested only for work that needs it.
- **D3 and D6 after two blocked versions** (2026-11-30, §6 step-back): owner: "Continue" (rev 3 of each; only the blocking rows re-check).
- **Login-GPU runs as a class** (2026-11-30, owner "Yes" to: "Do you want signed runs of up to about an hour on the swarm's one login node's GPU (no allocation billed) to go ahead without a separate yes each time? I would still tell you in one line before each one starts."). Signed runs (gate OK) of up to ~1 h on the swarm's single login node's GPU start without a per-run yes; the coordinator tells the owner one line before each starts. Nodes (salloc/sbatch) still need a yes per request.
- **D6 rev 4** (2026-11-30, third block, §6): owner "Yes" to one more revision (S4: name the prior and noise reading, w_D per arm). Owner, same day: "i don't want you to drop something just because you are unable to properly write it. thats just going to get kicked back by the closed auditor (at least it should be)": a task is never dropped because its contract keeps failing on how it is written; repeated blocks are fixed by better drafting (e.g. the theory admin drafts or checks the theory statements before submission), and a drop needs a reason about the idea's value (closed admin's R-H0c).
- **What the two-blocks step-back is for** (2026-11-30, owner: "you are overstating the original drop rule. That is to stop loops, not to stop the proper audit process... do you understand the difference?"). §6's "Two blocked versions, then step back" (L72) fires on a loop: the same finding returns, or revisions stop converging. Blocks on different, real findings that narrow the contract are the audit working; the proposer just revises (no owner question). A step-back is never a drop condition; it re-justifies value, and only a reason about the idea's value can drop a task.
- **Reading the theory, and workers as forks** (2026-11-30, owner: "only the theory and active masters need to read the full theory. The others should read summaries when needed, and mainly, stick to their own jobs. Thats why there is a distinction"; "we do need to make sure we are reading long documents as little as possible. Theory reads should be lowered if possible"; on fresh workers re-reading the frame: "I said not to do this... that was the whole point of forking from the masters"). (1) Only the theory and active masters read BEST_STEP and theory/ in full, once per instance. Closed, knowledge and code masters read the rulings digest (held/masters/RULINGS_current.md) and open a theory section only when a brief cites it. (2) Workers are forks of the active master (gated: "GATE: <ID>" line), not fresh agents started by the coordinator; a fresh agent is used only where a fork cannot be (the calibration auditor, which reads only keys and answers).
- **Structural changes after a pass** (2026-11-30, owner: "your lean is good" to: a structural change made after a task has passed "still goes back to the admins whose area it touches, and it's only wording edits and re-briefs of an unchanged contract that skip them"). A passed admin is not re-briefed for wording or for revisions that don't touch its area; a STRUCTURAL change goes to every admin whose area it touches, passed or not. The active admin decides which areas a change touches and records it in a column-0 `CARRIED: <new md5> roles=<roles whose signatures carry> | <one-line reason>` line (it replaces the coordinator's CARRY line); gate v6 counts an earlier-version signature only for the roles listed there.
- **MACHINERY workers** (2026-11-30, owner "yes" to a hook exemption: "tooling only, with no runs, and the code auditor reviews before anything is installed"). A prompt whose first line is `MACHINERY: <name>` (no GATE line) passes the task-start hook; it stages swarm tooling only (gate code, check scripts), runs nothing on a GPU, installs nothing; the code auditor audits before the coordinator installs. Started as a fork, never a fresh agent.
