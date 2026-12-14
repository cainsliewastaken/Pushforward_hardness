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
E9R.u1 revision 1 has passed the active, closed and knowledge audits (`records/pipeline/E9R.u1/audit_closed_c8a1ba69.json`, `audit_knowledge_c8a1ba69.json`, `audit_active_c8a1ba69.json`). If its end state there is later withdrawn or changed, this note is re-submitted saying so. A block on anything else does not move this note.

## The open gap (R-H9)
**Not filed.** No request file in `active/inbox/` carries this gap: an earlier job's write of one was reverted (dispatcher alarm 2026-12-14T12:07:20), and no write of this task can reach that folder. This note states the request; this revision's job sends it as an outbound follow-up to the active role, whose write set can hold the file. Until that file exists, the gap has no cover.
- **Question** (CE, θ_150 and θ_500, published SOAP against published Muon, each on its own trajectory; 1 seed, preliminary): what sets Γ, the null response of the past gradients per unit displacement (higher for SOAP), and what sets C_n against C_g, the coherence of the null parts against that of the gradients?
- **Facts:** DF103 (`knowledge/facts/DF103.md`).
- **Why unexplained:** E9R.u1's identity is an accounting split and does not say what sets a factor; no theory statement gives Γ or C_n/C_g.
- **Revive triggers, if not taken now:** (T1) a signed design contract uses the null share, or a transport or projection term, and needs Γ at its states; (T2) a second seed or problem gives a different end state.

The other two differences of the same record are E9R.u1.u2 (Verification 2's residual) and E9R.u1.u3 (step length). E9R.u1.u2's line about "how E9R.u1.u1 treats Verification 2" now reads on E9R.u1 revision 1.

## Merge text for THEORY.md
None.

## Done means
Signed; the task closes as covered by E9R.u1. Difference 1 of `records/facts/e9ru1_mem.json` is answered there.

## Lookups
Theory relied on: THEORY.md §2.8. Facts used: DF103 (1 seed, preliminary); no asset reused and none produced. Tried before: closed/INDEX.md OH2, OH3 (above); active: E9R.u1. Movement history: E9R.u1, E9R.u1.u1; stuck loop: no.

CHANGES: STRUCTURAL L27-L47 areas=active,closed,knowledge | the open gap is stated as not filed, with its question, facts and both revive triggers; the condition line reports the audits as passed
