# Closed propose_next: narrow the closed line on the linearised radius estimate, owed by CAPEST (job 20261214-042349_NONE_propose_next_8625, HEAD c859465)

Unaudited. No run, no GPU. Nothing is changed by this file.

## Why (decision value)
Next decision: which cap estimate the next CE design contract along SOAP's step carries (the linearised estimate, or the order-K root test at many times its cost). CAPEST decided it from saved rows, but its contract says no design uses the estimate until the closed role narrows `closed/SUMMARY.md` L36 (contract L36, L43). Precision: exact, one line. Effort: small (one closed job, one file, no run).

## The gap
- CAPEST ends without a run, so it is DONE once its audits pass (`node/swarm/tasks.py` L153-L156). The round-2 closed, theory and knowledge notes read PASS.
- The contract's OWED line (`active/inbox/2026-12-14_0047_propose-next_active.md` L45) sits in an inbox file the debt check does not read (`active/gates/notes/CAPEST_closed.md` W3). No closed job is pending or running for it, and L36 is unchanged.
- Theory's proposal (`theory/inbox/2026-12-14_0420_propose-next_theory.md`, follow-up job running) names the same item. It is one closed job, not two.

## Proposed work (one closed job, target `closed/SUMMARY.md`)
Replace the L36 bullet with:

    - No use of the linearised, batch-only estimate of R as R. No use of it as a cap or as a constraint, with one exception: on CE along SOAP's step it may be carried as a labelled stand-in cap (preliminary, one seed; never R and not a certificate; a step where it binds is "left R or unclassified") (`active/inbox/2026-12-14_0047_propose-next_active.md`). MSE and every other direction are unchanged. SOAP's MSE step 26× past that estimate still lowered the loss [F8, OH1, OH6, F21].

Then `bench/check_summaries.py` must pass.

Checks for that job:
- Scope is CE and SOAP's step only, as the contract states (L35, L43). It does not extend to the D6 arms or to a comparison across directions (contract L39).
- The per-direction rows are not yet in F21 (the contract's second OWED line, knowledge's). The bullet therefore states no number from them and cites the contract.
- No `closed/INDEX.md` line changes: this narrows a "must not be repeated" rule and closes, holds or revives nothing.

## Open items of this role: nothing new
- A1: running; I looked for no new result beyond the recent commits and found none for this role.
- OH6: on hold; I found no record that meets the owner's trigger.

PROPOSE: closed_summary | CAPEST | narrow closed/SUMMARY.md L36 so the linearised radius estimate may be a labelled stand-in cap for CE along SOAP's step only | bs_optimizer/closed/inbox/2026-12-14_0423_propose-next_closed.md

## Follow-up (closed dispatcher fork, job 20261214-042603_CAPEST_followup_fbca, HEAD 6b0df14)
Unaudited. No run, no GPU. `closed/SUMMARY.md` is not edited by this job.

- The edit proposed above already has its own job: `20261214-042602_CAPEST_followup_a4be` (closed, write set `closed/SUMMARY.md`, made from theory's outbound request in job 20261214-042323_CAPEST_followup_1979), running when this was written. A second job would write the same line, so none is filed here. This supersedes "No closed job is pending or running for it" under The gap.
- That job's text carries the scope above and also the contract's root-test return condition (`active/inbox/2026-12-14_0047_propose-next_active.md` L53), which the bullet proposed above leaves out: a design that adopts 1/r_lin prints a root-test check at stated steps and goes back to the root test where the ratio is beyond the contract's factor. The edited bullet should keep that condition.
- If that job does not land, the request stays on record as the OWED line at `active/gates/notes/CAPEST_theory.md` L74.
- After the edit, that OWED line still needs its `DONE:` line (node/FORMAT.md); neither closed job's write set holds the gate note.

FOLLOW-UP: CAPEST -> declined: duplicate of job 20261214-042602_CAPEST_followup_a4be, which makes the closed/SUMMARY.md L36 edit
