# Worker guide: using the other three directories (part of every active-task brief)

You work on a task in `active/`. You may read `theory/`, `knowledge/` and `closed/` at will. You never edit them; you submit to their `inbox/`. Use them as below, and record what you consulted in your contract (section "Lookups", at the end of this guide). A contract without that section is returned unaudited.

Always start with the summaries:
- `knowledge/SUMMARY.md`, then `knowledge/<optimizer>/SUMMARY.md`;
- `closed/SUMMARY.md`.

Every summary line cites ids, for example `[F1c]`. **Take every number from the cited fact section, never from the summary.**

## 1. Checking proposed mathematics (`theory/`)

Any mathematics your task relies on (a formula, a bound, a stability condition, a claim that some step is optimal) must be one of these:
- **(a)** already a statement in `../best_step/BEST_STEP.md` or `theory/`, marked [exact], or [truncation] with its parameter;
- **(b)** submitted and audited before it is used.

**How to check (a):**
1. Search `theory/THEORY.md` by its numbered sections, then:
   - §10.1–10.3 (the design statements: each optimizer setting and the statement that replaces it; the per-flop template; the pooled gain);
   - §7 (Theorem 7.1: the derivative of the gap) and §10.4 (other applications, listed and **not** derived);
   - BEST_STEP.md (Theorems 1–13, §5.1 ties, §8 "Not proved").
2. Cite the statement by its id ("BEST_STEP Theorem 8.2", "THEORY Theorem 7.1", "THEORY §10.1") and check its hypotheses against your setting.
3. A statement marked [open] or [not proved], or listed in BEST_STEP §8, **cannot** support a design or a prediction. A statement whose hypotheses fail in your setting cannot either. Examples: a statement that needs (U) when ties exist (BEST_STEP §5.1); a statement for squared error used on cross-entropy.
4. Check whether a truncation is involved: order 1, a diagonal, a linearised rate, a batch estimate. If so, name it and give its parameter (USER_RULES B2). A truncation is never the target.

**How to do (b):**
1. Write the statement, its proof, its hypotheses and its mark ([exact] / [truncation: what, parameter] / [open]).
2. Submit it to `theory/inbox/`.
3. The theory admin audits it. Until it is merged into `theory/`, nothing may rest on it.
4. If you need it before then, say so in your contract and mark the dependency.

**What not to do:**
- use an arbitrary constant where the theory or a measured fact gives the value, leave any constant undisclosed, rest a decision on an underived constant, or state a final result that rests on one (charter §5.4; in an interim test whose decision does not depend on the constant, a disclosed underived constant is allowed);
- call any object "the best step" unless it is the theory's object, with its check passed (rubric R-H1);
- question the owner's definitions (R and the best step) because an estimate disagrees with them (R-H2).

## 2. Looking up measurements (`knowledge/`)

**Facts and products:** read `knowledge/INDEX.md` and `knowledge/ASSETS.md`; judge which lines measure or hold what you need, then open `knowledge/facts/<ID>.md` for those (ids: `F#` SOAP, `AF#` Adam, `MF#` Muon, `DF#` our designs, `FL#` flop conventions, `KG#` known gaps; a superseded fact names its successor). Rows marked planned are products of contracts that have not run yet.

**What each fact gives you:**
- the measured numbers;
- the run folder and the commit of its code;
- the settings, seeds and states;
- the log path (`$SCRATCH/hn_logs/...`);
- its status: measured, interpretation, open, preliminary.

**Use it:**
- Cite fact ids.
- Respect the labels: a one-seed or one-state fact is **preliminary**. It may motivate a task, but no explanation or design may rest on it alone (USER_RULES D2).
- Interpretations are hypotheses.
- Need the raw data? Use the log path in the fact. Do not rerun what a fact already measured unless you state what is different and why that can change the answer (rubric R-H5).

**Which task produced a measurement, or is producing one:** `STATUS.json` (each entry's `file`, `status`, `history`) and the task files in `active/`.

**When you produce a measurement:** submit it to `knowledge/inbox/` as a fact naming the run folder it comes from and the commit of the code that produced it (R-H12); the hashes of logs and scripts stay in the run folder's provenance file (as `bench/sweep0b.sh` writes it: md5s, commit, clean tree, start and end blocks), not in the fact. The knowledge admin checks it before archiving.

## 3. Has this been tried before, and how did it end? (`closed/`, on-hold, history)

1. **`closed/INDEX.md` and `closed/SUMMARY.md`:** every closed, on-hold and retired item in one line each (what was tried, how it ended, what would revive it), and what must not be repeated. Open the record a line points to (`closed/README.md`, `active/ON_HOLD_2026-11-28.md`, the task file) only for the items that bear on your question.
2. **`active/ON_HOLD_2026-11-28.md` (OH1–OH6):** these were **not** settled. They are inconclusive (one seed, a re-implemented baseline, bugs). "Tried and failed" is not the same as "on hold". Each entry says **what would settle it**; a task that touches one must meet or address those conditions.
3. **`STATUS.json` histories:** where an item has been, and why. Before proposing to move anything between directories, check the stuck-loop rule (charter §8, rubric R-H14). A return that brings nothing new is not made; a return with new evidence is normal.
4. **`active/` tasks A1–A6 and their files:** is someone already doing it? If so, coordinate through an outbound request (it becomes a job for that task's role); do not duplicate it.

**If your approach was tried before:**
- state which entry it is;
- say what is different (seeds, size, a fixed bug, the proposed object instead of a crippled version, R from the exact source zeros (BEST_STEP Theorem 3) instead of an estimate);
- say why that difference can change the answer.

Otherwise the closed admin blocks the task.

## 4. Lookups: the section every contract must contain

```
## Decision (R-H00; first, owner 2026-11-28)
- Next decision this changes: <...>; precision that decision needs: <...>; expected effort: <small | medium | large> because <...>
- Stop condition: <the result that is good enough for that decision>

## Needed? (R-H0; answered by the proposer before the task is sent to audit, owner 2026-11-28)
- R-H0a, theory: does BEST_STEP or theory/ answer the question directly? <statement and section, or "not decided by the theory", for every quantity the task computes or measures>
- R-H0b, knowledge: do the facts already answer it? <fact ids and labels, or "not measured">; if re-measuring, the label it changes and why
- R-H0b, products: <each state, trajectory, reading or baseline the run needs or makes: "reused: <ASSETS row / fact id>", "planned by <contract>" or "made, because <what the existing one lacks>">
- R-H0c, closed: tried, closed, on hold, or flawed by design? <entries checked, or "none">
- So the task is: <a computation of what theory gives / a measurement of what is not known / not needed>

## Lookups
- Theory relied on: <statement ids, with hypotheses checked>; new mathematics submitted: <theory/inbox file or none>
- Facts used: <fact ids, with labels (preliminary or not)>; assets reused: <ASSETS.md rows>; facts and assets this task will produce: <ids, and for each asset its path and what it holds>
- Tried before: <closed entries, on-hold entries, active tasks consulted>; what is different and why it can change the answer: <...>
- Movement history checked: <ids> (stuck loop: no / yes)
```
