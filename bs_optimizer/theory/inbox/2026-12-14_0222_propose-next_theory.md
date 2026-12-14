# Theory proposal: merge the signed D4.u1 scale statement into THEORY.md (its merge job is held)

Proposer: theory dispatcher fork (propose_next job 20261214-022254_NONE_propose_next_7aeb, HEAD e5a1b79), 2026-12-14.
Nothing is derived here. No run, no GPU.

## Gap
- D4.u1's "Done means" item 1 (merge its statement into `theory/THEORY.md` §5) is not done: §5 has no statement about
  the line scale of a set of batch steps against that of their mean direction.
- The job that owed it, `20261214-021624_D4.u1_followup_1120`, is in the swarm queue's `theory/held/`: first reply
  refused for numbers without SRC, second attempt wrote `active/gates/notes/Tb_theory.md`, outside its write set
  (reverted). A held job does not run again by itself.
- The knowledge half of the same task has its own commit (ad18f8f), so it is not re-proposed.

## Decision value (R-H00)
- Next decision: the step scale at which the next memory-gain design steps and at which gains are compared (D4.u1,
  "Decision"). Until the merge THEORY.md does not say that a comparison states each arm's scale.
- Precision: exact transfer of checked algebra.
- Effort: small (one merge).

## Needed? (R-H0)
- R-H0a: not a measurement; Theorem 2.4 and Propositions 5.10 and 5.12 give the scales, the corollary is not written in.
- R-H0b: a grep of `theory/THEORY.md` finds no such corollary.
- R-H0c: not a repeat; the held job left no commit on THEORY.md.

## What the merge has to do
Source: `theory/inbox/D4.u1.md`, section "Statement", items 1–4. Check: `theory/inbox/2026-12-14_0209_propose-next_theory.md`,
section "Theory check of items 1–4" (verdict PASS) and "What the merge has to say".
1. Add items 1–4 in §5 as a corollary of Proposition 5.10 (not a second proposition), with the proof (expand the
   quadratic; the cross term vanishes because the deviations have zero mean; factor the difference), marked
   [exact for Φ₁; finite batch set; truncation: order 1, R dropped, kernel at θ].
2. State: a comparison of gains or memories states the scale at which each arm is stepped.
3. State: the target of a noisy step's scale is s* (Proposition 5.10); c_u and s_b read on D use x, so they are oracle
   readings, not a design's estimator; a predictable estimate of s* stays open (Proposition 5.12).
4. No state numbers beyond a pointer.

## For the job that takes this up
- A follow-up made from a proposal may write only this file. The merge is therefore to be asked as an outbound request
  to theory with target `bs_optimizer/theory/THEORY.md`.
- The merge job writes THEORY.md only. Gate notes (Tb and any other) are not part of it.
- Keep decimal numbers, section numbers included, out of the reply text, or give each a SRC pointer.
