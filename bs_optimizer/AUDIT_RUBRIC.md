# Audit rubric

The auditor did not do the work it audits. Score every item **PASS / FAIL / N/A** with evidence (file, line, number). **Any FAIL on a hard item means BLOCK.** Soft items are reported, and the owner decides. Be skeptical: when a problem is found, do not talk yourself into accepting it. A finding you would excuse is still a finding.

## Hard items (any FAIL = BLOCK)

**H1. Object identity.**
- Is every object compared what the text says it is?
- Is the reference the theory's object (charter §2), computed as defined?
- Is every stand-in named as one, and never called "best"?
- **Worked example (FAIL, 2026-11-28):** a diagonal order-1 optimum, labelled "best", raised the loss, and SOAP beating it was read as SOAP beating the best step.

**H2. R and the definitions.** R is the owner's region of convergence (BEST_STEP §3), computed from the series by the root test. An estimate of R (linearised, batch-only) is labelled an estimate and is never used to question the definition.
- **Worked example (FAIL):** steps outside the linearised estimate were reported as "a finding about the definition".

**H3. Truncations.**
- Every truncation is stated, with its order as a parameter (USER_RULES B2).
- No truncation is treated as the target.
- An explanation is validated against measurement before anything is built on it.
- **Worked example (FAIL):** code hard-coded at order 1 in transport, gain degree and source rates, while the theory had order $k$.

**H4. Baseline.** The baseline is published SOAP, unmodified, with its rate swept until the best rate is inside the range, at 3 seeds (knowledge F1b). The flop count is the same for every arm.
- **Worked example (FAIL):** a re-implementation 27% off published SOAP was used as the baseline at one rate.

**H5. Not a repeat.** Checked against `knowledge/`, `active/` and `closed/`. A repeat states what is different.

**H6. Theory-backed reason.** A proposed design, change or theory application cites:
- the statement of BEST_STEP.md or `theory/` it relies on;
- the facts in `knowledge/` that say what current optimizers do on this point;
- why the change does better.

Not acceptable: "it might help", or a component taken from the theory but combined with an underived constant without saying so.
- **Worked example (FAIL):** transport added to SOAP's fixed $\beta_1$. The instability was predictable from measured $\eta p\lambda$.

**H7. Explain before building (USER_RULES A16).** No new method runs while a result that bears on it is open. A result that disagrees with its prediction stops the work.
- **Worked example (FAIL):** the SOAP+transport hybrid ran while four earlier results were unexplained.

**H8. Predictions and cost written before the run.** The predictions are numbers. The cost is in flops and wall time. The per-flop case says why the run could beat SOAP on accuracy per flop, or which question it answers that gets closer.
- **Worked example (FAIL):** a 40-arm grid costing 3.7× SOAP per step, with no prediction of a per-step gain that large.

**H9. Closing.**
- A move to `closed/` meets all five conditions of charter §8, including the owner's explicit approval.
- A negative result from one seed, one state, an untuned baseline or a bugged setup is a fact with caveats, not a closure.
- **Worked example (FAIL):** six directions closed on one-seed results with a known bug and an untuned baseline.

**H10. Compute.**
- One login node at a time, through `bench/runq.sh`.
- No Slurm without the owner's yes and account.
- Interactive allocations, not sbatch (USER_RULES A9).
- A smoke test of the exact command first.

## Soft items (reported; the owner decides)

- **S1. Seeds and states.** Is a claim from fewer than 3 seeds or a single state labelled preliminary, and kept out of explanations (USER_RULES D2)?
- **S2. Numbers traceable.** Does every number have a log path and the script's md5?
- **S3. Vocabulary.** "Mode" means kernel mode; a direction in SOAP's basis is a weight-basis mode; Gauss–Newton is not called "curvature" (USER_RULES B3).
- **S4. Scope of claims.** No overstatement (USER_RULES D1). "Not significant" is not "no effect" (D4).
- **S5. Reproduction.** Did `check_repro.sh` print `REPRO OK` in this session?

## Output format

```
VERDICT: PASS | BLOCK
H1..H10: PASS/FAIL/N/A — evidence
S1..S5: PASS/FAIL/N/A — evidence
Required fixes (for BLOCK): numbered, each minimal
```

The verdict is recorded in the direction's file, under the contract it audits.
