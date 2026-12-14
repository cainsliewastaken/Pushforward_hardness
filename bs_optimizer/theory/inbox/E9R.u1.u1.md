# E9R.u1.u1: covered by E9R.u1 revision 1 (no end state and no DF103 update of its own)

Theory expert's dispatcher forks: draft job 20261214-114728_E9R.u1.u1_draft_f3cc; revision job 20261214-120247_E9R.u1.u1_revise_5f86. Opened by `bs_optimizer/records/facts/e9ru1_mem.json`, difference 1. No run, no code change.

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved) Obeyed: nothing is claimed about either.

**Why question:** which exact factor makes SOAP's memory carry a larger null-space share than Muon's (CE θ_150, θ_500)?

Labels: 1 seed (5), CE, two states, single synthetic problem, preliminary. Nothing is ranked.

## Decision (R-H00; first)
- **Next decision this changes:** which contract carries the end state and the DF103 update: E9R.u1 alone. This task adds neither.
- **Precision:** the same question, saved file (`results.json`, md5 6c7acfd83152a963d9eddbad10efc323), rule and end state in both contracts.
- **Effort: small** (reading two texts; no run).
- **Stop condition:** met. E9R.u1 revision 1 reads end state (b), "several factors: Γ, C_n" (bs_optimizer/theory/inbox/E9R.u1.md:79).

## Needed? (R-H0a–c)
- **R-H0a theory: partly.** THEORY.md §2.8 gives the mechanism and no factor's size (bs_optimizer/theory/THEORY.md:207).
- **R-H0b knowledge: measured.** DF103 has every factor (bs_optimizer/knowledge/facts/DF103.md:9); the end state is read from them by E9R.u1 revision 1 (bs_optimizer/theory/inbox/E9R.u1.md:79).
- **R-H0c closed: not tried.** The nearest entries, OH2 and OH3 (on hold, bs_optimizer/closed/INDEX.md:17), ran a transport term, not this split.

## Why nothing is left for this task
The draft's one addition was a bound, |ln s(m) − ln s(a)| ≤ 0.070, between SOAP's saved first moment m and the sum a that is split. E9R.u1 revision 1 compares the two measured shares instead: they agree to under 0.001 in the logarithm (bs_optimizer/theory/inbox/E9R.u1.md:70). Both leave every carry test as it is.

## Condition
E9R.u1 revision 1 has passed the active audit (`records/pipeline/E9R.u1/audit_active_c8a1ba69.json`); the knowledge and closed audits are pending. If it is blocked on reading the end state there, this note is re-submitted saying so. A block on anything else does not move this note.

## The open gap (R-H9)
What sets Γ, and C_n against C_g, is filed as `bs_optimizer/active/inbox/2026-12-14_1205_theory_why-task-request-E9R.u1-gamma.md` (facts DF103; revive T1, T2). The other two differences of the same record are E9R.u1.u2 (Verification 2's residual) and E9R.u1.u3 (step length). E9R.u1.u2's line about "how E9R.u1.u1 treats Verification 2" now reads on E9R.u1 revision 1.

## Merge text for THEORY.md
None.

## Done means
Signed; the task closes as covered by E9R.u1. Difference 1 of `records/facts/e9ru1_mem.json` is answered there.

## Lookups
Theory relied on: THEORY.md §2.8. Facts used: DF103 (1 seed, preliminary); no asset reused and none produced. Tried before: closed/INDEX.md OH2, OH3 (above); active: E9R.u1. Movement history: E9R.u1, E9R.u1.u1; stuck loop: no.

CHANGES: STRUCTURAL L1-L41 areas=active,closed,knowledge | the note's own end state is withdrawn in favour of E9R.u1 revision 1
