# Charter: an optimizer from the best step (owner-approved structure, 2026-11-28)

Every agent working in `~/Pushforward_hardness/bs_optimizer/` reads this file, `~/Pushforward_hardness/best_step/BEST_STEP.md` and `~/Pushforward_hardness/feature_learning/NERSC/fl_experiments/USER_RULES.md` in full before doing anything else. It also reads `STATUS.json`, the last entries of `PROGRESS.md`, and the parts of the four directories (§8) that its task touches. Then it writes its restatement (§6) and waits for it to be checked. Before its first GPU run it runs `bench/check_repro.sh` (§9). This file outranks any other note in this folder, and any summary of it.

## 1. The goal (owner's words, 2026-11-28)

"start trying to use this theory to improve/develop an optimizer." Two directions:
- **Memory:** "We need some way to guess the kernel and the uncertainty. these are the two, perfect memory things... find the cheapest way to do it well."
- **Operator:** "how to take the gauss newton step without actually computing the kernel eigenmodes... We need to find a way to get as close to this as possible, while staying cheap."

The criterion: "I care about accuracy/flops." An expensive step is fine if it learns proportionally faster. Memory is the second concern: assume the network is massive.

Which runs to make: "either you think it has a chance to beat soap, or it will teach you something that lets you get closer to an optimizer that beats soap. Dont waste my time and compute."

The method: "Figure out WHY something works, and what can be improved. thats what the benchmark is for. Then design improvements." "There is a clear target to iterate against, the best step theory."

## 2. The target

- **The best step** (BEST_STEP §4, Theorem 5): the lowest-loss step inside $R$. Here $R$ is the region of convergence of the expansion of the network in its weights (§3), and the objective is the **summed series at all orders**. $R$ is the owner's definition. It is computed as Theorem 5 states, from the series' own coefficients by the root test. Never question $R$ because an estimate of it disagrees with something; check the estimate instead.
- **The batch best step** (BEST_STEP §7): the same, for the conditional-mean statistics given what the step saw.
- **On the bench**, the computable reference at a state $\theta$ is the full-data best step $d^*$: minimise the real loss on a large fixed set that stands for the data, inside $R$, with $R$ checked by the root test along $d^*$. This is Theorem 10.4's case, where the step knows the targets, and it is the limit memory aims at.
- **Truncations are not the target.** Order-$n$ objectives $\Phi_n$, diagonal models, linearised radii and batch estimates are rungs used to understand the target. When an optimizer beats a truncation, that is a fact about the truncation.

## 3. The method, in this order (no stage starts before the one above it is done)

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
- **Baseline:** published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, md5 d90c23e2…, unmodified), rate swept until the best rate is inside the range. Re-implementations are not baselines.

## 5. Failure modes already seen (check every plan against these)

1. **Optimising or comparing against a truncation** as if it were the target. 2026-11-28: a diagonal order-1 "best" step that raised the loss, reported as if SOAP beat the best step.
2. **Treating an estimate of $R$** (linearised, batch-only) as $R$, and questioning the owner's definition when the estimate disagreed.
3. **Building before explaining.** 2026-11-28:
   - a 40-arm grid that could not win per flop;
   - SOAP + transport run while earlier results were open.
4. **Combining a derived quantity with an underived constant.** A design with an underived constant is blocked unless the owner approves it explicitly. A disclosed constant is allowed only in a stated control arm ("EVERY choice you make needs to be as a result of the theory"). Transport with SOAP's fixed $\beta_1$ was unstable, and that was predictable from measured $\eta p\lambda$.
5. **Untuned or re-implemented baselines.** A SOAP re-implementation that differed from published SOAP on squared error by 27% at rate 0.02 (10.60 against 14.53), by 55% the other way at rate 0.03, and by 3% best against best (10.60 against 10.95).
6. **Claims from one seed or one state** stated as findings.
7. **Order hard-coded at 1** (USER_RULES B2). Every series order is a parameter.
8. **Proposing designs without a theory-backed reason** they can do better than what exists.
9. **Stuck loops between directories.** A task that keeps returning to the same place in the same state, on a cycle of any length, is a conflict between directories or their auditors, not progress. A task that moves around a cycle but **changes** each time (new results, new facts, a new version, settle conditions met) is the system working, and is not a loop (owner, 2026-11-28).

## 6. Gates for every task

- **Restatement (first output of every agent):** the goal, the reference, and which stage of §3 the task belongs to.
- **Pre-run checklist (written, checked by the active-directory auditor for duplication and theory backing, and by the theory auditor, who adds the prediction; §7):**
  - Which object is compared with which? Is the reference computed or a stand-in?
  - Which series orders are involved?
  - The predicted result, as a number.
  - The cost.
  - Which result would change the next step.
- **After a run:** every fact about an existing optimizer is submitted to `knowledge/inbox/` (merged into `knowledge/<optimizer>/` by the knowledge lead), even when it was measured inside an active direction. Facts about a direction's own design are submitted to `active/inbox/` (§8, §9), with status explained / open. A result that disagrees with its prediction is explained before anything else runs.
- **Compute:**
  - one login node at a time;
  - any Slurm job needs the owner's explicit yes and the account;
  - interactive allocations, not sbatch (USER_RULES A9).

## 7. Roles (owner, 2026-11-28; the owner's words are in the appendix)

**Purpose.** This structure exists to keep the work on track so that nothing falls through the gaps, not to run many agents. Few agents are active at a time (owner, 2026-11-28).

**Leads (orchestration).**
- **The main lead** (one) manages the four directory leads and the worker agents. It:
  - reads `STATUS.json` and `PROGRESS.md`;
  - decides which tasks run, and in what order;
  - writes every brief (§9);
  - sends each contract to its auditors in parallel, and sequences the steps after that;
  - synthesises the results;
  - reports to the owner.

  It is the only writer of `STATUS.json`, `PROGRESS.md` and `AUDIT_LOG.md`, and the only agent that makes git commits (one at a time).
- **A directory lead** (one each for `knowledge/`, `active/`, `closed/` and `theory/`) manages that directory's auditor(s). It is the **only writer** of the canonical files in its directory: it merges the submissions in its `inbox/` (§9), keeps the directory's summary, and reports to the main lead.

Under the leads there are four kinds of auditor, one per directory, each with its own job, and worker agents. No auditor does the work it audits. Every auditor also checks charter compliance, using `AUDIT_RUBRIC.md` for the items that concern its job.

**Closed-directory auditor.**
- Checks that every item in `closed/` is properly closed: it meets §8's closure standard, and its experiments were not flawed by design and explored all the options.
- When it finds one that is not, it writes into `active/` (a new direction or an addition to an existing one) exactly what must be done to close that avenue properly. The entry in `closed/` is then marked "reopened, see active/…".
- **Summaries:** it keeps `closed/SUMMARY.md`: what was tried, what was learned, and what must not be repeated, in a page that other agents read instead of every closed file.

**Theory auditor.**
- Audits every new experiment before it runs. It writes a **prediction** of the result, backed by the theory (BEST_STEP.md, `theory/`) and the current facts in `knowledge/`. It is a guess, but a theory-backed one, never a random one; it gives the number and the reasoning that produces it, and is recorded in the direction's contract.
- After the run it compares the result with the prediction. **If the prediction was wrong, the theory is lacking.** It writes a new task into `active/`: find out why the prediction failed.
- Its job is to make sure the current theory is still applicable. No guessing and no random trying.

**Knowledge auditor.**
- Makes sure `knowledge/` can explain the behaviour of every optimizer recorded there: why one optimizer is better than another for a given problem or set of hyperparameters. Every such difference in the facts has an explanation, or an open task in `active/` to find one.
- **Summaries:** it keeps `knowledge/<optimizer>/SUMMARY.md` for each optimizer (what it does, its strengths and weaknesses, which facts support each, what is unexplained), and `knowledge/SUMMARY.md` comparing the optimizers.

**Active-directory auditor.**
- Makes sure no open task in `active/` duplicates another, or anything in `closed/`.
- **Pushes back on any task not backed by theory:** a task without a theory-backed reason (R-H6) wastes compute and is returned to its author, or flagged to the owner.

**Worker agents (non-auditors).**
- Work on tasks in `active/`, and may read the other three directories at will. Summaries come first; full files when a detail is needed.
- Their job is to find how to improve the optimizer **using the theory**: a derivative trick (`theory/TOOLS.md`), defining optimal hyperparameters, or modifying existing optimizers to be more efficient in accuracy per flop.
- They follow the method of §3 and the operations of §9. Their results go to `knowledge/` (facts about optimizers) and to the task's file in `active/`.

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
- Every item (direction, fact, closed entry) carries a **movement history** in `STATUS.json`: one record per move. Only the main lead writes it. Each record has:
  - date, from, to, the role that moved it, and the reason;
  - **evidence**: the fact, result and contract-version ids the move rests on;
  - **changed**: what is new since the item last left the directory it is moving to.
- **A move is a stuck loop only when both hold:**
  1. the item would return to a directory it has been in before, on a cycle of any length;
  2. nothing about it has changed since it was last there: no new fact or result in its evidence, no new version of its contract or content, no settle condition newly met, no new decision by the owner. The same evidence offered with a reworded reason counts as unchanged.
- **Returning with something new is not a loop** and proceeds normally, however many times the item has been around the cycle. Example: a task goes `active/` → result in `knowledge/` → new task in `active/` with that result.
- **A stuck loop is never moved automatically.** The item stays where it is. The main lead sends it to the owner with its full history and the conflicting verdicts, and nothing moves it until the owner rules.
- **The five main auditors** (the main lead and the four directory auditors) check every proposed move against the history before it is made (rubric R-H14). The check is whether the item has changed, not whether it has moved before.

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
- **Directory lead:** the submissions are merged, the summary is regenerated, and `bench/check_summaries.py` passes.
- **Main lead:**
  - updates `STATUS.json` (status fields only);
  - appends to `PROGRESS.md` (date, roles, what was done, what is next, open items) and to `AUDIT_LOG.md`;
  - makes one local git commit with a descriptive message.

Never push without the owner's yes.

**Results go to files, one writer per file** (Anthropic: subagents write artifacts and pass references back; state kept in JSON with only some fields editable; git for every change).
- **Submissions.** A worker or auditor never edits a canonical file. It writes a **new** file into the inbox of the directory concerned:
  - `knowledge/inbox/`, `active/inbox/`, `closed/inbox/` or `theory/inbox/`;
  - named `YYYY-MM-DD_HHMM_<role>_<topic>.md`.

  It returns only that path and a short verdict. New files never collide.
- **Merging.** The directory lead merges each submission into the canonical files, citing its path, then moves it to `inbox/merged/`. The main lead never relays results second-hand.
- **State.** `STATUS.json` is written only by the main lead, and only in its status fields. `PROGRESS.md` and `AUDIT_LOG.md` are append-only and written only by the main lead.
- **Commits.** Only the main lead commits, one commit at a time, after each merge. A bad change is reverted through git.

**Brief template.** Every delegation to an agent contains these fields; a brief missing any field is not sent.
- **Objective:** one sentence, and the charter stage it belongs to.
- **Read first:** the exact files and sections.
- **Inputs:** states, scripts, logs (paths).
- **Output:** what to produce, in which file, in which format; and what to return (paths and a verdict, nothing else).
- **Boundaries:** what not to do (no new methods, no closing directions, no Slurm, no edits outside the named files), and what other agents are doing, so work is not duplicated.
- **Done means:** the contract (below).
- **Compute:** whether runs are allowed, and only through `bench/runq.sh`.

**Contract before work.** Before any run or derivation, the worker writes into the direction's file:
- what "done" means;
- how it will be verified;
- its own numeric expectations.

Then:
- the active-directory auditor checks it for duplication and theory backing;
- the theory auditor writes the theory-backed prediction (§7).

Both record PASS or BLOCK in the same file. No work starts without both PASSes recorded. After the run the theory auditor records whether the prediction held.

**Evaluator separation.** Audits are done by the auditor of §7 whose job it is, never by the agent that did the work, and are scored against `AUDIT_RUBRIC.md` with its hard thresholds. A worker never grades its own work.

**Summaries never drift from the facts:**
- **Facts carry stable ids** (`F#`, `AF#`, ...). An id is never reused or renumbered; a changed fact is superseded by a new id.
- **Every claim in a summary cites the ids it rests on,** in square brackets, for example `[F1b]`. Any number in a summary must appear verbatim in a cited fact.
- **Summaries are regenerated from the facts** by their directory lead after every change to the facts, never patched by hand.
- **`bench/check_summaries.py` must pass before a summary is committed.** It checks that every cited id exists and that every number in each summary line appears in a cited fact.
- **Agents use summaries to find things,** and take numbers from the fact itself.

**Auditor calibration** (Anthropic: tune evaluators against real cases, starting from about 20, and read their logs):
- `audit_calibration/` holds cases built from real failures, plus control cases that must pass.
- Before an auditor's verdicts are trusted in a session, it is run on the calibration cases for its role. It must reach the expected verdict on every one, and the result is appended to `audit_calibration/LOG.md`.
- Every audit verdict is appended to `AUDIT_LOG.md` (date, auditor role, item, verdict, the rubric items that failed), so the owner can spot-check them.
- When the owner disagrees with a verdict, that case is added to the calibration set.

**Effort rules:**
- one agent for a single measurement or a single audit;
- 2–4 agents in parallel only for independent questions (different optimizers, states or measurements);
- never more agents than independent questions;
- derivations stay with one agent and get an independent audit;
- an agent stops when its contract is met, not later.

**Compute across agents.** Every GPU run goes through `bench/runq.sh`. It holds one lock for the whole project, so only one run is ever active, on one login node.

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
