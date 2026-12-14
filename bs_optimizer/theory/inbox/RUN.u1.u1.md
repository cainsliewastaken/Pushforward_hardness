# RUN.u1.u1: why the order-2 coefficients a_2, b_12 on u1 (MSE) have their signs and sizes at a state, and why the deciding term changes from k = 60, 100 to k = 300, 500

Drafted by the theory expert's dispatcher fork (job 20261214-105819_RUN.u1.u1_draft_a9a2). Opened by the record `records/facts/runu1.json`, difference 1 (fact DF96). Derivation plus a reading of saved output: no run, no code. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

a_2 and b_12 belong to the order-2 cut of the line series, a truncation and a design choice of a scale rule, not the best step. One step per state, MSE, 1 seed (5), a direction chosen post hoc: preliminary.

## Decision (R-H00)
Next decision: whether a run is spent on the cause of these signs, and whether a rule that raises the line order on a direction may assume the sign of a_2 or b_12 in advance (shorten or lengthen without reading them at the state).
Precision: yes or no on each; no number is needed beyond the signs and the ratio |t_2/t_1| already saved.
Effort: small (one derivation, one CPU reading of a saved file; no run).
Result: **no run, and no sign may be assumed.** The sign is fixed by the data at the state, not by the network or the direction's descent property (Identity 2). DF74's decision (order 1 on u1) is not reopened.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.6 defines a_j, b_jl (bs_optimizer/theory/THEORY.md:177); the theory gives no sign or size for them at a state and records the cause as open (bs_optimizer/theory/THEORY.md:737, bs_optimizer/theory/THEORY.md:944).
R-H0b knowledge: partly. The coefficients, the deciding-term counts and the large set's signs are measured (bs_optimizer/knowledge/facts/DF96.md:12, bs_optimizer/knowledge/facts/DF96.md:23); why F's coefficients have those signs is recorded open there (bs_optimizer/knowledge/facts/DF96.md:32).
R-H0c closed: not_tried. LSORD.u1 (bs_optimizer/closed/INDEX.md:37) is the several-step order question, another object.

## Premise (R-H0p)
The difference holds in the saved output (DF96): the term t_2 = 3 b_12 η_1 decides all changed batches at k = 60 and 100, t_1 = 2 a_2 decides all at k = 300 and 57 of 62 at k = 500. No claim is made about the best step, R, training or the end loss. "Deciding" is a label of RUN.u1's readout, not a theory object.

## Identities (exact at any θ, any direction u, squared error; N = batch × positions, r = f(θ) − y in the sign of Theorem 2.6, z_j the outputs' Taylor coefficients along u)
With φ(η) = |f(θ+ηu) − y|²/(2N) and β(η) = |∂_η f(θ+ηu)|²/N:

1. b_11 = β(0), a_2 = (φ''(0) − β(0))/2, b_12 = β'(0)/4.
   So a_2 is half the part of the line curvature that is not output sensitivity (the residual against the outputs' second derivative along u), and b_12 is a quarter of the rate at which output sensitivity grows along u. |b_12| ≤ (b_11 b_22)^½.
2. **No sign from the network or from descent.** Replace (y, u) by (2 f(θ) − y, −u). Then r → −r, z_1 → −z_1, z_2 → z_2, so a_1, b_11, b_22 and the loss at θ are unchanged, and a_2 → −a_2, b_12 → −b_12. A direction that descends on y with a_1 < 0 descends on the reflected targets with the same a_1. Hence at the same weights, with the same first-order loss slope and the same b_11, b_22, both signs of a_2 and of b_12 occur, by the choice of targets. No statement that uses only the architecture, θ, and the descent property of u can give either sign. (For u = −P g with P not depending on the sign of g, −u is the same rule applied to the reflected targets' gradient.)
3. **Which term is larger.** |t_2/t_1| = 3 |b_12| η_1 / (2 |a_2|). If a_2 < 0 and S(η_1) > 0, t_1 has the opposite sign to S and cannot be the deciding term.

## The four states (reading of `$SCRATCH/hn_logs/bso_RUNU1/mse/runu1_mse.pt`; post hoc, preliminary)

| k | batches with a_2 < 0 / b_12 < 0 (of 64) | cos(z_1, z_2) on F = b_12/(b_11 b_22)^½ | batch \|t_2/t_1\|: median (min, max) | batches with \|t_2/t_1\| > 1 |
|---|---|---|---|---|
| 60 | 64 / 0 | +0.556 | 1.02 (0.64, 3.31) | 37 |
| 100 | 41 / 64 | −0.327 | 8.15 (1.81, 92.6) | 64 |
| 300 | 64 / 32 | +0.0035 | 0.031 (0.0016, 0.30) | 0 |
| 500 | 63 / 64 | −0.077 | 0.19 (0, 6.4) | 5 |

What follows from 1–3 and these numbers:
- k = 60: a_2 < 0 and b_12 > 0 on every batch. The changed batches have S > 0, so t_2 (or t_3) decides by sign, whatever the size of t_1 (Identity 3). The sensitivity along u1 is growing (β'(0) > 0).
- k = 100: b_12 < 0 on every batch and |t_2| > |t_1| on every batch: the sensitivity along u1 falls fast enough that the cross term dominates.
- k = 300: z_2 is nearly orthogonal to z_1 (cos 0.0035; the batches split 32 / 32 on the sign of b_12, so its sign is not resolved), and |t_2| < |t_1| on every batch: the residual-curvature term decides.
- k = 500: |t_2/t_1| > 1 on 5 batches, matching DF96's 5 batches decided by t_2.

So the change of the deciding term between the states is a change in the alignment of z_2 with z_1 (b_12) against its alignment with the residual (a_2). That is a description by the identities, not a cause.

## What stays open
Why the targets at θ_k lie on the side of the outputs that gives these signs, and why the alignments have these sizes. It is a property of the path that led to θ_k; no statement of BEST_STEP or theory/ speaks to it (§8: nothing about more than one step). No measurement is proposed: by the Decision above, no outcome would change a choice now, and a rule that needs a_2 or b_12 reads them at the state. The size of a_2 against its bound |r|·|z_2|/N is not read: |r| is not in the saved file and no decision needs it. Revive condition: a design that takes an order above 1 on a direction and needs the coefficients' sign before reading them.

## Run and cost
No run. The table is a CPU reduction of the saved file (seconds, login node): per state, counts of the signs of `batch["a2"]`, `batch["b12"]`; `F["b12"]/sqrt(F["b11"]*F["b22"])`; the median, minimum, maximum and count above 1 of `|3*batch["b12"][i]*eta1[i]/(2*batch["a2"][i])|`. It writes nothing.

## Done means
1. This note is audited and signed; RUN.u1.u1 closes as decided from the saved output.
2. A theory inbox update adds Identity 2 as one sentence beside the LSORD.u2 statement (theory/THEORY.md:737) and row O4-a: the signs of a_2, b_12 are not fixed by the network or the direction; a rule must read them at the state. Row O4-a stays open.
3. A knowledge inbox note updates DF96's open item with the table and the revive condition (post hoc, 1 seed, preliminary).

## Predictions
None: no run; the reading above was made while drafting.

## Lookups
Theory relied on: Theorem 2.6 (theory/THEORY.md:177), Proposition 5.13b and the LSORD.u2 statement (theory/THEORY.md:737). Facts: DF96, DF74, DF69 (preliminary, 1 seed, MSE). Saved product reused: `bso_RUNU1/mse/runu1_mse.pt`. Tried before: LSORD.u2 (signs of the move, not of the coefficients' cause), RUN.u1 (batch against F), LSORD.u1 (on hold, several steps).
