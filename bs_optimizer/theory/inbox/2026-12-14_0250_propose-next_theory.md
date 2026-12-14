# Theory proposal: can the noisy step scale s* be estimated from past steps' readings, with no extra matrix product?

Proposer: theory dispatcher fork (propose_next job 20261214-025049_NONE_propose_next_fba6, HEAD e53940b).
Nothing is derived here. No run, no GPU. Unaudited.

## Gap
- `theory/THEORY.md` Proposition 5.10 gives the target of a noisy step's scale, s*. Its corollary says c_u and s_b read
  on D use the full gradient, so they are oracle readings. Proposition 5.12 and §5.14 (d) item 4 leave a predictable
  estimate of s* open, and §5.14 (e) lists the independent-numerator scale's bias as open.
- The signed independent numerator costs extra gradient sequences every step (§5.11b). The numerator that costs nothing
  (the step's own memory dotted with its direction) overshoots (§5.14 (e), fact DF10).

## Question for the derivation
A fresh batch drawn after step t gives a gradient whose inner product with u_t is a reading of the loss's slope along
u_t at the point the step reached. At order 1 that slope has mean zero over the draws when the scale equals s*. Do past
slopes of this kind, with u^T G u or a difference of slopes as the denominator, give an estimate of s* that is
predictable for a later step, and what are its bias terms?
To be settled, each proved or marked:
1. Conditional unbiasedness of the slope reading under Theorem 3.3's fresh-draw hypothesis.
2. Which of Lemma 3.5's hypotheses it keeps: the reading may set later steps' scales only, never step t's own.
3. The terms left out: order above 1 (a difference of slopes contains residual curvature), drift of s* between states
   (a window parameter), the cap at steps where it binds, the case u^T G u near zero.
4. The count: matrix products, state.
Outcomes: (A) an estimator with its bias terms stated, to be read at saved states against s_b before any design uses it;
(B) a term that no parameter removes, named, and the line is dropped with that reason.

## Decision value (R-H00)
- Next decision: the scale estimator of the next memory-gain design (the decision D4.u1 and D4.m1 lead to).
- Precision: whether such an estimator exists with no term of order one left uncontrolled. A factor of 2 in s* suffices
  until a design is priced.
- Effort: small (algebra; no compute).

## Needed? (R-H0)
- R-H0a theory: partly. The target (Proposition 5.10) and the breaking case (Lemma 3.5(1)) are there; no estimator is.
- R-H0b knowledge: partly. DF10 measures the overshoot of the self-memory numerator. A search of `knowledge/INDEX.md` and
  `knowledge/facts/` for secant, hypergradient, next batch and predictable scale found nothing.
- R-H0c closed: a search of `closed/INDEX.md` for the same words found nothing. The D3 contracts matched those words;
  the lines read concern a next-batch scale for the current step, which is the breaking case. The closed role should
  confirm that no step-size adaptation line was tried and dropped.

## Limits
- One step's scale at one state. Nothing about training, the final loss or the best step; R enters only through the cap.
- No damping, fraction or trust level as input: any weight is computed from moments, and a window length is a truncation
  parameter.

## For the dispatcher
- The held job `20261214-021624_D4.u1_followup_1120` asks for the D4.u1 merge into THEORY.md §5. That corollary is now in
  the file (after Proposition 5.10), so the held job has nothing left to do.
