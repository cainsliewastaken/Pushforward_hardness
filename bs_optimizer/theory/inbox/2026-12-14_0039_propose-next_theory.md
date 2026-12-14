# Theory proposal: DERIV per-candidate step costs on the merged S1 counts (D3, D4, D6)

Proposer: theory expert fork (propose_next job 20261214-003901_NONE_propose_next_0257, HEAD 1b1ed1f), 2026-12-14.
Nothing is derived in this file yet.

## Gap
`theory/THEORY.md` L576: `OWED: reconcile DERIV stages 2–4 provisional costs with S1 and assemble the D3, D4, D6
per-candidate totals | DERIV | none`. L572 states why: each candidate needs its own read sets b_x. No job is queued
for it. S1 is checked and merged (§5.11b, L513), so what S4 was waiting on for its cost side now exists
(assignment E12, `active/gates/ASSIGNMENTS.json` L149: S4 on S1 by a theory fork, each stage checked by a separate
theory fork).

## Decision value (R-H00)
- **Next decision:** which design piece is built next, by S4's objective E[Δ_c]/(S1 cost)
  (`active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md` L75).
- **Precision:** 15% between candidates (same file, L12). L13: cost cannot separate D3, D4 and D6 at 15% until S1's
  exact counts exist.
- **Effort:** small. Sums of §5.11b rows with each arm's read sets; no GPU, no training run.

## Work (a theory fork)
1. For each candidate (D3 with the independent numerator, D4 arms A1 and A3, D6's two CE priors), and for SOAP as the
   reference: list the step's pieces from the arm's signed contract and its code (`bench/d3_scale.py`,
   `bench/d4_onestep.py`, `bench/d6_onestep.py`, file:line), and sum their §5.11b rows. CE. Step cost only;
   diagnostics excluded (L570).
2. A read-set size that only the measurement fixes (a 1024-sequence reference set, for example) is not a design cost.
   Where no contract or theory statement fixes a design's b_x, give the total as a function of b_x / B. Row 3 is 3F
   per b_u / B, so this can dominate the total; do not choose a value.
3. State, per pair, whether the costs differ by more than 15%, or from which b_x they do.
4. Say which provisional costs in stages 2–4 (`theory/inbox/merged/`, the stage-4 note's scale and root-test costs,
   and c₀ in the data-per-step statement, Theorem 5.7) change on the S1 counts, and whether any conclusion changes.
   Show SOAP both as executed and as FL1 counts it (§5.11b L563–564).
5. What this does not settle: the decrease side. S4 also needs the measured paired decreases (S5); cost alone picks no
   design unless two candidates tie on decrease.

## Output
Write the totals into this file under "Totals". A theory fork that did not write them checks them; on a pass it sends
the merge into `theory/THEORY.md` §5.11b as an outbound job (write path THEORY.md), with a `DONE:` line carrying the
OWED line's text exactly. A follow-up reply that quotes numbers needs `SRC: <path>:<line>` for each (the S1 follow-up
was refused for this).
