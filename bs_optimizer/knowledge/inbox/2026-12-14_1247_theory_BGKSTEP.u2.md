# BGKSTEP.u2: A1's carried-prior shrink on MSE splits into the reading's norm (1.9×) and |m⁻|/|x̂| (8.9×); the diagonal transport's factor accounts for 2.1 of the second

Fact submission (task BGKSTEP.u2; signed derivation `theory/inbox/BGKSTEP.u2.md`, md5 c3d80a0c44105031e811991abb217888; audits active, closed, knowledge PASS). Statement in THEORY, the BGKSTEP.u2 bullet after Theorem 3.2. Answers DF88 Open (2) in part; belongs beside DF88.

**Labels:** preliminary; single problem; MSE; 1 seed (5); one run; one training batch per state; post hoc, not a prediction; no reading has an SE; gains are weight-basis stand-ins, never Theorem 12's χ_k. CPU read of saved states; the script was not saved (keys mm, nu, lam, g, step of `state_t*.pt`). No run, no code change.

## Readings (run `bgkstep_mse_a12`, code commit 2515e662)

A1 = fixed gain 0.1, A2 = pooled gain ppool. m⁻ = carried prior entering step t; x̂ = that step's training-batch gradient reading; s = the recursion's fixed-point factor at that state's g and η (THEORY).

| arm, t | \|m⁻\| | \|x̂\| | \|m⁻\|/\|x̂\| | cos(m⁻, x̂) | η | g (A2: mean over tensors) | s |
|---|---|---|---|---|---|---|---|
| A1 30 | 31.32 | 31.2 | 1.00 | +0.96 | 0.00072 | 0.105 | 0.99 |
| A1 60 | 16.04 | 14.81 | 1.08 | +0.72 | 0.0086 | 0.100 | 0.92 |
| A1 80 | 3.635 | 12.82 | 0.28 | +0.04 | 0.046 | 0.100 | 0.68 |
| A1 100 | 1.844 | 16.30 | 0.11 | −0.52 | 0.098 | 0.100 | 0.48 |
| A2 30 | 24.61 | 22.79 | 1.08 | +0.93 | 0.0025 | 0.613 | 1.00 |
| A2 100 | 14.40 | 20.10 | 0.72 | −0.29 | 0.0075 | 0.651 | 0.99 |

- A1, t = 30 to 100: |m⁻| falls 17.0× = 1.91 (reading's norm) × 8.9 (|m⁻|/|x̂|). The transport's factor s gives 2.1 of the 8.9 [truncation: g and η constant over the window].
- The remaining factor, about 4, is a residual not attributed to a cause.
- A2: s stays about 1 at the mean gain, and |m⁻|/|x̂| stays of order 1.

## Beside it (already a fact, not measured here)

The signed note lists `bgprior_align_mse` as not run; it had run, as its audits noted. DF97 holds α = 51.325 (SE 1.53, 1 seed, preliminary) at this note's A2 t = 100 state. The note's decision reads A1's states only and does not change.

## Open

DF88 Open (2) stays open for the residual factor and for the sign of the prior's product with a fresh gradient at A1's states (`bgkstep_mse_read_a1`, planned). Opens as a task: a signed design contract sets the gain, the memory's window or the transport order from the prior's norm, or that read is negative at 2 SE at one of t = 80, 90, 100.

## Sources

- DF88; DF97. Run `$SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/` (run.log, provenance.txt, out/). Assets reused: the saved states and step logs; none made.
