# DERIV follow-up: stage S1 (the cost model) is already delivered

Author: theory follow-up fork (job 20261214-023833_DERIV_followup_9623), HEAD 86c3f70. No run, no GPU. Nothing in
`theory/THEORY.md` is changed. Contract: `active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md`
(cited as C).

## Answer
S1 is not missing. It was written, checked by a theory fork that did not write it, and merged as `theory/THEORY.md` §5.11b
(sources: `theory/inbox/2026-12-14_0013_propose-next_theory.md`, check `theory/inbox/2026-12-14_0029_propose-next_theory.md`).
The per-candidate totals built on it are in the same subsection (`theory/inbox/2026-12-14_0039_propose-next_theory.md`),
and stage S4 is `theory/THEORY.md` §5.14. It is not rewritten here. The record that asked for this job ("stage S1 cost
model, unassigned since 2026-12-01", `STATUS.json` DERIV `next` and the swarm task file) is stale.

## What S1 must deliver (C L39–48) and where it is
| deliverable | where in §5.11b | mark |
|---|---|---|
| cost per step in F (FL1, matrix products only), exact counts in shapes, B, k, rk, L | step-cost table rows 1–10; "Units, symbols, marks"; "Shapes at LLM scale" | [count]; part reproduced on CPU [count, run] |
| state memory per parameter | table column "state per parameter"; SOAP paragraph (bench total and per-tensor formula) | [count]; SOAP's state checked against the optimizer's |
| G-products, jvp, NS-k, CG-k, Kronecker basis and refresh, per-sequence ς̂², transported prior of order j, O5 of order k, rough R | rows 2, 3–3c, 6a–6d, 7a–7c, 8–8c, 9a–9e, 4, 5–5c | as per row |
| code file:line and md5s; no F18/F20 totals | in the rows; "Code counted (md5)" | — |
| step cost apart from diagnostic cost | "Diagnostics, kept out of every step cost" (list by name); totals below | — |
| CG to tolerance: fixed count, or read per state with its spread | row 6a | data-dependent count |
| refresh L as amortised cost; LLM shapes | rows 6d, 7c, 10; "Shapes at LLM scale" | [model]; [truncation: dense layers] |

## Measured against assumed
- Counts: exact as counts. Those marked [count, run] were reproduced on CPU with a flop counter on the bench model.
- Assumed: amortisation over L steps [model]; LLM shapes as dense layers [truncation]; the FL1 convention itself
  (a convention, not a measurement; F is the bench's own).
- Data-dependent, to be read where used and not part of S1: the CG iteration count k; the fraction of steps a cap
  certificate leaves undecided (§5.14 (b)).

## The one item C names that §5.11b does not print with numbers
OH1 v4 step and diagnostic costs, in the logs' series_flops units (not FL1; do not add them to §5.11b's totals):
- CE: design-only 119.5 F (arm 1) and 115.0 F (arm 2), diagnostics 133.9 F (`knowledge/facts/FL1.md` L16).
- MSE: design-only about 970 and 965 F, diagnostics about 116 F (C L44, as the contract states them; computed from code
  and settings).

## Not delivered by S1, and why none of it needs a run now
- $1/\hat m$ has no per-step count (§5.11b row 5c). C's list names the rough R as a root test of order K, which is counted.
  A count for $1/\hat m$ is owed only if the cap-estimator work proposes it as the certificate; it is a count from code.
- Transient memory of per-sequence readings at LLM shapes depends on the implementation (C predicted it stays open).
- The per-flop value of a lagged operator (E11) is a decrease, not a cost: §2.5 gives ê(L); its value is [open] (§5.14 (e)).
- Carried wording W-J1 (`active/gates/notes/DERIV_active.md` L113, "first order, size [open]"): §5.11b and Proposition 5.12
  together say this. W-J2 (the contract's CHANGES numbering) is the contract author's.

No measurement is needed for S1, so no run, contract or owner question follows from this item.

## What DERIV still has
The contract's stop for the derivation (C L16: S4's update stated with its marks, each input labelled measured, derived or
open) reads as met by §5.14. S5, the validation on measured paired decreases, is the measurement task S5COMMON's
(C L92–105); §5.14 (e) records its readout as not scored. Whether DERIV's state becomes DONE is not theory's to set; a
closed follow-up (TG-a6497d971d) waits on it.

FOLLOW-UP: DERIV -> answered: bs_optimizer/theory/inbox/DERIV_S1.md
