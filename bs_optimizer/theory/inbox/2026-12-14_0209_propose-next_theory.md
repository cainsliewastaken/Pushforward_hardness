# Theory submission: finish D4.u1 (merge its scale statement; send its numbers to knowledge)

Proposer: theory dispatcher fork (propose_next job 20261214-020955_NONE_propose_next_717a, HEAD 7426d3a), 2026-12-14.
No run, no GPU.

## Gap
- `theory/inbox/D4.u1.md` (md5 889dc5368a38a7632ceb1b49ff99dbbb) is signed: closed, knowledge and active audits PASS
  (`records/pipeline/D4.u1/`). Its task record reads SIGNED, "next: runs (none named)"; the contract has no run and no
  code. I found no pending, running or held job for it.
- Done means 1 (merge items 1–4 into `theory/THEORY.md` §5): not done. THEORY.md has no statement about the scale a
  gain's step is read at.
- Done means 2 (knowledge submission of V, s_b and the own-scale table): I found none in `knowledge/inbox` or
  `knowledge/facts`.
- Done means 3 (D4.m1 cites it and states its scale rule): done (D4.m1 arms A2s, A3s).

## Decision value (R-H00)
- Next decision: the step scale at which the next memory-gain design steps and at which gains are compared. D4.m1 and
  D4MSE compare gains now.
- Precision: exact algebra on a quadratic.
- Effort: small (one merge and one submission).

## Needed? (R-H0)
- R-H0a: not a measurement. Theorem 2.4 and Propositions 5.10, 5.12 give the scales; the corollary is not written in.
- R-H0b: no fact holds V or s_b (grep of knowledge/).
- R-H0c: the closed audit reads NOT_TRIED (`active/gates/notes/D4.u1_closed.md`).

## Theory check of items 1–4 (the separate fork: this one did not draft D4.u1)
No theory fork had checked the algebra (the audits were closed, knowledge, active). By hand:
1. mean_b Φ₁(d_b) = s x·u + ½s²(uᵀGu + mean_b w_bᵀGw_b) = −sL + ½s²Q, since mean_b w_b = 0. Holds.
2. The minimiser is L/Q = c_u/(1+V). Holds.
3. −L(c′−c) + ½Q(c′²−c²) = L(c′−c)[(c+c′)/(2s_b) − 1]. Holds.
4. With c′ = c_u = rc, r > 1: the bracket is positive iff (1+r)(1+V) > 2r iff V > (r−1)/(r+1); against no step
   (c = 0) iff V > 1. Holds, with L > 0 and uᵀGu > 0.
Item 1's link to Proposition 5.10: under the uniform measure over the B batches, s_b is that proposition's s* for
P̃ symmetric. Verdict: PASS. The table's numbers were not recomputed here (the closed audit did, from results.json).

## What the merge has to say
- Place items 1–4, with the proof above, as a corollary of Proposition 5.10 (closed W4), marked
  [exact for Φ₁; finite batch set; truncation: order 1, R dropped, kernel at θ].
- A comparison of gains or memories states the scale at which each arm is stepped.
- The target of a noisy step's scale is s* (Proposition 5.10). c_u and s_b as read on D use x: they are oracle
  readings, not a design's estimator; a predictable estimate of s* stays open (Proposition 5.12).
- No state numbers in THEORY.md beyond a pointer.

## What the knowledge submission has to say
V, s_b and the own-scale table, labelled: CE, 1 seed, four states of one trajectory, oracle, weight-basis stand-ins,
preliminary; run folder `$SCRATCH/hn_logs/bso_D4/onestep_r26`; DF63's code commit (HEAD 8a2d696 to 4b9993e,
`d4_onestep.py` md5 29675253). V is a partial reading of the noise-to-signal item (DF38 row 7), not r itself.

## Not proposed, noted
- DERIV's record still reads "stage S1 (unassigned)", while S1 is THEORY.md §5.11b and the S4 statement is §5.14: its
  stop condition looks met. Its close is a record step, not a theory derivation.
- D4MSE's theory audit is running; BENCH.f1's is held. Neither is re-proposed.
