# RUN.u1.u2: at k = 60, is the order-2 move on u1 the batch sample's or the state's

Drafted by the theory expert's dispatcher fork (job 20261214-105819_RUN.u1.u2_draft_ed21). Opened by `bs_optimizer/records/facts/runu1.json`, difference 2 (fact DF96: AGREE 0.846154 on 13 changed batches, between the 0.5 and 0.9 conventions of `theory/inbox/RUN.u1.md`). A reduction of that run's saved output: no run, no code change. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Every order here is a truncation and a design choice of the scale rule, not the best step. Every cap is a root-test estimate, not R. F is a stand-in for the full data. MSE, 1 seed (5), direction chosen post hoc, one step per state: preliminary.

## Decision (R-H00)
Next decision: whether a design that raises the line order on u1 has to read its order-2 coefficients on more data than the batch at a state like k = 60, or whether what makes the move there is something a better order-2 estimate does not contain (the order-1 scale's position against the cap).
Precision: counts over the 13 changed batches of the sign of the line model's slope at η_1 when the batch's coefficients are replaced by F's, first the order-2 ones, then all.
Effort: small (one CPU reduction of saved coefficients, done below).

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.6 (theory/THEORY.md:177) gives the order-2 line model; it gives no sign or size for a_2 or b_12 at a state (theory/THEORY.md:737, row theory/THEORY.md:944).
R-H0b knowledge: partly. DF96 has the sign agreement of the order-2 term at the batch's η_1 (knowledge/facts/DF96.md:6, :12) and reads k = 60 as mixed; it does not have F's slope at η_1, so it does not say whether F's model makes the move.
R-H0c closed: not_tried. LSORD.u1 (closed/INDEX.md:37) is the several-step order question, another object.

## Premise (R-H0p)
The difference holds in the saved output: at k = 60, 13 of 64 batches have η_2 < η_1 and F's coefficients give the batch's sign of S(η_1) on 11 (knowledge/facts/DF96.md:12). No claim here is about the best step, R, training or the end loss.

## Identity [exact, given the order-2 line model]
S(η) = 2a_2 + 3 b_12 η + 2 b_22 η² (the derivative of φ_2 − φ_1 is η S(η)). **[shape: a_2 < 0 and b_22 > 0]** Then S has exactly one positive root η_x, and for η > 0, sign S(η) = sign(η − η_x): the order-2 term shortens above η_x and lengthens below it.

Proof. S(0) = 2a_2 < 0, the leading coefficient is positive, and the product of the two roots is a_2/b_22 < 0. ∎

So on a changed batch with S_b(η_1) > 0, F's term has the batch's sign exactly when η_1 > η_x of F. AGREE is the share of the changed batches whose order-1 scale lies above F's root: it compares two roots with the batch's η_1, not two coefficient sets on their own.

## Method
From `runu1_mse.pt` (md5 caeb7fe62a7def59e379d794120d7600), state k = 60: per batch a_1, a_2, b_11, b_12, b_22, η_1, η_2, cap; F's five coefficients. At each changed batch's η_1 the slope of the line model is φ' = (a_1 + b_11 η_1) + η_1 S(η_1); on these batches η_2 < η_1 exactly where φ' > 0 (13 of 13, DF96). The same slope with (i) the batch's order-1 part and F's S, (ii) F's order-1 part and F's S.

## Result (post hoc, 1 seed, preliminary)
F's root is η_x = 0.0024208. The batch roots over 64 batches have mean 0.0022635, sd 0.00046, range 0.00070 to 0.00304.

| replaced by F's | changed batches with the batch's direction (shorter) |
|---|---|
| sign of S(η_1) only (AGREE, DF96) | 11 of 13 |
| the order-2 term, batch order-1 kept: φ' > 0 | 5 of 13 |
| the whole order-2 model, at the batch's η_1: φ' > 0 | 0 of 13 |

- **The sign of the term.** 11 changed batches have η_1 above F's root and 2 (batches 1 and 16, η_1/η_x = 0.992 and 0.962) have it below, as the identity says.
- **The move.** 10 of the 13 have η_1 at the cap estimate and 3 are interior order-1 minima (batches 1, 8, 16). φ' > 0 needs the order-1 slope a_1 + b_11 η_1 to be small against η_1 S: on the 13 batches it is between −42 and 0, against −145 to −227 for F's order-1 slope at the same points. F's whole model is still falling at all 13 (slope −126 to −231).
- **F's own move.** F's order-1 scale is 0.0036280 and the first minimum of F's order-2 model is 0.0033195: F's term shortens F's own scale too (S_F > 0 there). Both lie above the cap estimate of every one of the 64 batches (0.00141 to 0.00281), so under those caps F's two scales coincide at the cap and F makes no move. F's own cap estimate was not saved and is not claimed.
- The same test at k = 500, for DF96's reading there: S_F at F's order-1 scale is −2.50, so F's term lengthens F's own scale, the batches' direction.

## Answer to the question
Split, and the two halves are now named. The **sign of the order-2 term** above η = 0.00242 is the state's: F shortens there, and 11 of the 13 batch scales are above it. The **move** η_2 < η_1 under the cap is the batch sample's: with F's whole order-2 model it happens on none of the 13, because it happens only where the batch's own order-1 slope has nearly vanished at η_1. DF96's "mixed" stays as read under RUN.u1's conventions; this count is a second, post hoc readout and replaces no number.

For the decision: reading a_2 and b_12 on more data would not by itself remove the move (the order-2 swap alone leaves 5 of 13, and these then depend on the batch's order-1 part); what differs from F is where the batch's order-1 model puts its minimum against the cap. That is the estimate of the order-1 scale and the cap (Propositions 5.12, 5.12a), where LSORD.u2 already put the miss. No design or run changes; order 1 stays on u1.

Not covered, no task asked: F's own cap estimate at k = 60 (F's two scales differ under a cap only if it exceeds 0.00332); why F's a_2 and b_12 have their sizes (row O4-a, open); whether the batch scales' offset from F's optimum is the batch's or the truncation's (RUN.u2).

## Predictions
None: every number is computed from the output of a finished run.

## Done means
1. A knowledge inbox submission records the table, the answer and the three uncovered items, labelled post hoc, 1 seed, preliminary, stand-in, naming `runu1_mse.pt`, its md5 and the run's commit (ea6cf5f5). It updates DF96's k = 60 line: term's sign the state's on 11 of 13, the move the batch sample's on 13 of 13.
2. theory/THEORY.md, under "Task LSORD.u2": the identity above, one line, with its shape premise, and that sign agreement of the term does not give agreement of the move (the move also needs the order-1 slope at η_1).

## Run and cost
No run, no code. The reduction was done in the drafting session on a login-node CPU (seconds, no GPU, nothing written outside this file). Script, for the audit (`shifter --image=nersc/pytorch:26.01.01 python -I`):

```python
import torch, math
S = torch.load('/pscratch/sd/c/cainslie/hn_logs/bso_RUNU1/mse/runu1_mse.pt', map_location='cpu', weights_only=False)
P = lambda C, e: 2*C['a2'] + 3*C['b12']*e + 2*C['b22']*e*e
root = lambda C: (-3*C['b12'] + math.sqrt(9*C['b12']**2 - 16*C['a2']*C['b22'])) / (4*C['b22'])
R = S['states'][60]; B, F = R['batch'], R['F']
bat = [{n: B[n][i] for n in B} for i in range(64)]
x = torch.tensor([root(c) for c in bat], dtype=torch.float64)
print(root(F), float(x.mean()), float(x.std()), float(x.min()), float(x.max()), min(R['top']), max(R['top']))
ch = [i for i in range(64) if R['eta2'][i] < R['eta1'][i]]
n = [0, 0, 0]
for i in ch:
    e, C = R['eta1'][i], bat[i]
    d1, d1F = C['a1'] + C['b11']*e, F['a1'] + F['b11']*e
    n[0] += P(F, e) > 0; n[1] += d1 + e*P(F, e) > 0; n[2] += d1F + e*P(F, e) > 0
    print(i, e, e/root(F), e == R['top'][i], d1, d1F)
e1F = -F['a1']/F['b11']
lo, hi = 0.0, e1F
for _ in range(80):
    m = (lo + hi)/2
    lo, hi = (m, hi) if F['a1'] + F['b11']*m + m*P(F, m) < 0 else (lo, m)
print(len(ch), n, e1F, lo)
F5 = S['states'][500]['F']; print(P(F5, -F5['a1']/F5['b11']))
```

## Lookups
Theory relied on: Theorem 2.6 (theory/THEORY.md:177); Propositions 5.12, 5.12a.
Facts used: DF96 (knowledge/facts/DF96.md), DF74 (F's secant positive on the 13 batches, knowledge/facts/DF74.md:12).
Tried before: none found in closed/INDEX.md for this object; RUN.u1 is the parent.
Reused product: `bso_RUNU1/mse/runu1_mse.pt` (knowledge/ASSETS.md:189); the fact produced is the entry of Done means 1. Movement history: new task from fact difference 2; no stuck loop.
