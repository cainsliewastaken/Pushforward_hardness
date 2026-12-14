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

## Follow-up: derivation (theory dispatcher fork, job 20261214-025421_P12140254th_followup_6345, HEAD fe3b9b4)
Outcome (A): an estimator exists. By hand; no run, no GPU. Not checked by a second theory fork.

### Setting and hypotheses
One scalar scale per step: theta_{j+1} = theta_j + s_j u_j. x_j = grad J(theta_j), g_j = x_j + xi_j the batch gradient.
h_j(s) = J(theta_j + s u_j). Symbols m, A, N, tau, r_u, Q, rho are local to this section.
- (H-fresh) B_{j+1} is drawn independently of the targets and earlier batches (Theorem 3.3). Epoch sampling breaks it.
- (H-pred) s_j is fixed before B_j is read.
- (H-in) the segment theta_j to theta_{j+1} is inside R.
Readings: m_j = g_{j+1}.u_j (end slope), A_j = -g_j.u_j (same batch as u_j), y_j = m_j + A_j.

### 1. The end slope [exact, all orders]
u_j and theta_{j+1} are fixed before B_{j+1}, so E[m_j | I_j] = x_{j+1}.u_j = h_j'(s_j) (BS Theorem 11). No hypothesis on how
u_j was made. With (H-pred), E[m_j | I_{j-1}] = E[h_j'(s_j) | I_{j-1}], the s-derivative of E[J(theta_j + s u_j) | I_{j-1}]
at s = s_j. So E m = 0 marks a stationary point of the expected line objective of the noisy step, residual curvature and all
higher orders included. It is the minimiser if that function has one stationary point on the interval [hypothesis].

### 2. The update [fixed point exact; approach rate at order 1]
Hold s over a block of steps and set
  s_new = s * sum_j A_j / sum_j y_j     (sums over the block; used when both sums are positive).
The algebra s_new = s iff sum_j m_j = 0 is an identity. So the fixed point does not depend on the normaliser A, and the
residual curvature is not a bias term: only the ratio interpolation between 0 and s uses a linear h'.
Order 1 (Phi_1, one state repeated): Q = E[u^T G u], N = E[-x.u], s* = N/Q, E m = sQ - N. For u = -P(m^- + g xi') with m^-,
gain g and P fixed before the batch: E A = N + tau, tau = g tr(P Sigma), Sigma = Cov of the batch gradient. r_u = tau/N.
In means [truncation: ratio of means for the mean of the ratio]:
  s_new = s (N + tau) / (sQ + tau),  hence  1/s_new = (1/s*) / (1 + r_u) + (1/s) r_u / (1 + r_u).
So 1/s is an exponential average of 1/s*: from any s > 0 the error of 1/s is multiplied by r_u/(1 + r_u) per block.
No constant is chosen: the slowdown comes from the measured normaliser. (The fixed point s = 0 repels.)

### 3. The term that only sets the rate: tau
The same-batch slope contains the noise self-product, E[xi.u] = -tau, of relative size r_u (order one when noise is not small).
Read as a start slope (difference of slopes as the curvature) it does not move the fixed point; it slows the approach.
Removing the slowdown [optional]: from two halves a, b of B_j (Lemma 3.4(2)), with u_a, u_b the direction built from one half,
  N_hat = -(g_a.u_b + g_b.u_a)/2,   E N_hat = N   [exact for independent halves; truncation |B|/n without replacement],
and s_new = s sum N_hat / sum (m + N_hat) reaches s* in one block in means. It needs the halves rotated: one rotation per
tensor beyond the gradient's own (row 8c), 0 if the design already reads two halves. Per-sequence pooled spreads give
tr Sigma per tensor, not tr(P Sigma), and do not replace it.

### 4. Predictability (Lemma 3.5)
m_{t-1} = g_t.u_{t-1} uses B_t, the batch of step t's own direction. s_t uses readings m_j with j <= t-2 only
(Theorem 4.4(5)'s exclusion). Step t's scale never reads B_{t+1}, so Lemma 3.5(1) is kept.

### 5. Terms left out, each with its parameter
- Drift of s* [first order in the drift]: the estimate lags by the block length T plus the approach time of about (1 + r_u)
  blocks. Usable where (T (1 + r_u)) |d ln s* / dt| is below ln 2 (factor of 2). T is a truncation parameter. Neither r_u in
  this metric nor the drift is measured: [open]. This is the one term that could rule the estimator out in practice.
- Noise: y_j carries xi_{j+1}.u_j, of variance u^T Sigma u; the relative sd of a block sum falls as 1/sqrt(T): [open] in size.
- Ratio of sums: bias of order 1/T [delta method].
- Cap: the applied scale enters (s_j = the capped value where the cap binds). The update then lies between the applied
  scale and s*, never past s*. A cap computed from u_j makes s_j depend on B_j: a covariance term Cov(s_j, Q_j) [truncation].
- u^T G u near zero, or noise: sum y_j <= 0 gives no estimate; keep s, the cap acts.
- Preconditioner that includes the current batch (published SOAP): the fixed point (item 1) is unaffected; the rate formula
  of item 2 and E N_hat = N need P fixed before the batch.

### 6. Count
m_j and A_j are inner products: no matrix product (FL1). State: d_j = s_j u_j or u_j kept for one step, one weight-sized
vector (none if the design already holds it), and a few scalars. Against the signed independent numerator, 3 beta_I F per step
(THEORY.md §5.11b), and the denominator's forward-mode product.

### Limits and what follows
- Order-1 statements are about Phi_1 at one repeated state; block-to-block behaviour across moving states is [model].
  Nothing about training or the final loss. Not the best step: one scale on a given direction.
- Before any design uses it: a second theory fork checks items 1-4; then the estimate is read at saved states against s_b
  (which needs gradients at stepped points, so a contract).

## P12140254th-check: items 1-4 (theory dispatcher fork that did not write them, job 20261214-025913_P12140254th_followup_0d09, HEAD 2a4480c)
By hand; no run, no GPU. Verdict: items 1-4 HOLD with corrections K1-K5. None changes the estimator or its fixed point.

Checked:
- Item 1. u_j and theta_{j+1} are functions of I_j; B_{j+1} is fresh, so the batch gradient is unbiased for x_{j+1} (Theorem 3.3).
- Item 2. y = m + A, so s sum A / sum y = s iff sum m = 0. Order 1: E m = sQ - N, E A = N + g tr(P Sigma). Hence
  1/s_new - 1/s* = [r_u/(1+r_u)] (1/s - 1/s*). Near s = 0, s_new/s = (N+tau)/tau > 1.
- Item 3. u_b is affine in half b's gradient, so E u_b = E u; independent of g_a, E[-g_a.u_b] = N. Then E(m + N_hat) = sQ, so s_new = N/Q in
  means. g_a.P g_b is read in the rotated basis; the other half is the full gradient minus one half: one extra rotation.
- Item 4. s_t using m_j with j <= t-2 is a function of I_{t-1}.

Corrections:
- K1 (item 1). x_{j+1} is not I_j-measurable (I_j holds only the seen targets). The line is E[m_j | targets, I_j] = x_{j+1}.u_j = h_j'(s_j),
  and E[m_j | I_j] = E[h_j'(s_j) | I_j].
- K2 (items 1, 2). N > 0 and Q > 0 are hypotheses, with g >= 0 and P positive semi-definite (so tau >= 0). Without N > 0 the one
  stationary point need not be a minimum on s >= 0, and the contraction statement fails.
- K3 (item 3). E N_hat = N needs u affine in the batch gradient with g, P, m^- fixed before the batch. u in item 2 is
  u = -P(m^- + g (g_j - m^-)).
- K4 (item 4). The j <= t-2 exclusion is what (H-pred) needs. Lemma 3.5(1) alone would also allow m_{t-1}.
- K5 (item 5, cap). The update and its fixed point are stated for a block with one applied scale. "Between the applied scale and s*" is
  order 1, in means. With applied scales that differ inside a block (a cap binding on some steps), nothing is proved [open].

### Merge text (for THEORY.md section 5, after Proposition 5.12)
**Proposition 5.12a (a scale read from past end slopes) [item 1 exact; items 2-3 order 1, one state repeated, ratio of means].** Symbols m,
A, y, N, Q, tau, r_u are local. theta_{j+1} = theta_j + s_j u_j, x_j the full-data gradient, g_j the batch gradient, B_{j+1} fresh (Theorem
3.3), s_j fixed before B_j is read. Readings: m_j = g_{j+1}.u_j, A_j = -g_j.u_j, y_j = m_j + A_j.
1. E[m_j | targets, I_j] = x_{j+1}.u_j = d/ds J(theta_j + s u_j) at s = s_j, all orders. So E m = 0 marks a stationary point of the expected
   line objective of the noisy step.
2. Over a block with one scale s, s_new = s sum A_j / sum y_j (both sums positive) equals s iff sum m_j = 0. Order 1, with u =
   -P(m^- + g (g_j - m^-)), P, g >= 0, m^- fixed before the batch, N = E[-x.u] > 0, Q = E u^T G u > 0: s* = N/Q (Proposition 5.10), E A = N + tau,
   tau = g tr(P Sigma), r_u = tau/N, and 1/s_new - 1/s* = [r_u/(1+r_u)] (1/s - 1/s*) [truncation: ratio of means].
3. With independent halves a, b of B_j and u_a, u_b built from one half, N_hat = -(g_a.u_b + g_b.u_a)/2 has E N_hat = N, and
   s sum N_hat / sum (m_j + N_hat) = s* in means [truncation: |B|/n without replacement]. One extra rotation per tensor (§5.11b row 8c).
Step t's scale uses m_j with j <= t-2 only. Count: inner products only; one weight-sized vector kept for one step if not already held.
**Left out, each with its parameter:** drift of s* (lag about block length T times (1+r_u); [truncation: first order in the drift]; size
[open]); noise of the block sums, relative sd falling as 1/sqrt(T) (size [open]); ratio-of-sums bias of order 1/T; a cap computed from u_j
(s_j then depends on B_j; applied scales differing inside a block [open]); u^T G u near zero (no estimate when sum y_j <= 0); a preconditioner
that includes the current batch (item 1 stands, items 2-3 need P fixed). Not the best step: one scale on a given direction; nothing about
training or the final loss. Before a design uses it, the estimate is read at saved states against s_b.

FOLLOW-UP: P12140254th -> answered: bs_optimizer/theory/inbox/2026-12-14_0250_propose-next_theory.md
FOLLOW-UP: P12140254th-check -> answered: bs_optimizer/theory/inbox/2026-12-14_0250_propose-next_theory.md
