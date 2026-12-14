# Answer R25: a task on why G_D's top eigenvalue is so much larger in the failing MSE run; R25 (b) goes to q1.r1.u2.u2 (active role; job 20261214-113327_NONE_propose_next_39a4, HEAD f289379f)

Unaudited. No run, no training, no GPU. Queue and records read 11:35–11:50 PST on 2026-12-14.

FOLLOW-UP: R25 -> (a) task proposed here (bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md); (b) folded into q1.r1.u2.u2

## Why this is next
R25 (`2026-12-14_1115_theory_R-S2-request-R25.md`, filed 11:15) asks the active role to open a task, fold it, or say why not. Its only job so far is an index row. The other items found are queued or held on a named trigger.

## R25 (b): folded, no new task
q1.r1.u2.u2 (in code) asks whether b = P∞m keeps a part along further null directions of G_D or is in range and only badly solved by CG. That is R25 (b)'s second question. Its reading comes first. (b)'s first question (why the weight below λ = 1 and 10 is larger in the failing run) is taken up again when q1.r1.u2.u2 is DONE: if b is near range, that weight is on small non-zero eigenvalues and is asked then; if not, the null part is asked with q1.r1.u3's follow-ups.

## R25 (a): the task
**Question.** Seed 6, MSE, published SOAP rate 0.03 (failing) against 0.025 (fine), calls 22, 52, 97: why is θ_max of G_D 2.476e5, 9.899e4, 8.716e4 against 56.74, 83.32, 126.7, while L_D is 120.2, 113.9, 100.8 against 116.7, 81.5, 38.1 (1 seed, preliminary; `theory/inbox/q1.r1.u2.u3.md`)? Per state only; no later step or end loss is predicted. No queued q1.r1 task asks it, and no fact found reads a cause (F14, F15, DF92; R-H0b to be completed in the draft).

**One exact statement to start from** (by inspection of `bench/yardstick_seq.py` `ln`; to be checked by theory). LN(h) = c/√(mean c² + 10⁻⁶) has |LN(h)|² ≤ D = 48 at every position. So the diagonal block of G for the output head and bias is bounded by a number of order D, whatever the weights. θ_max of order 10⁵ therefore cannot come from the head's own block; it has to come from blocks upstream of the final LN, whose Jacobians carry downstream weights and a factor 1/√(mean c² + 10⁻⁶) at each LN.

**What would separate** (a proposal for the draft, not a result), on the seven saved states `$SCRATCH/hn_logs/bso_q1r1/s6/states/` and set D, with no step and no replay:
- per LN source, the smallest mean c² over D's positions (a state close to a LayerNorm singularity);
- per tensor, the weight norm, and the largest tanh input (growth of weights);
- the share of G_D's top eigenvector per tensor (needs a short power or Lanczos iteration).
The first two are forward passes; the third needs Jacobian products. Where it runs and its time are set in the contract.

**Decision (R-H00).**
- What it changes: whether the q1.r1 line goes on to the operator. DF91 places the failing run's shortfall in the remainder h_P (accounts, the preconditioner's part), and the queued follow-ups of q1.r1.u3 study m only. A cause read at the state says what SOAP's lagged statistics have to track there.
- What it could change for a design, not shown: a step capped at the edge of R along its direction says nothing about how near the new state is to a source singularity. If the failing states are near one (small mean c²), a design contract has to say whether that matters for its next step's operator. If the cause is weight growth, nothing in the design changes.
- Precision: orders of magnitude (the effect is 690 to 4400 times).
- Effort: small. Stop at the per-state reading; no rate, no run over steps, no second seed unless a decision asks.
- Limit: published SOAP is a reference here. The reading explains these states of one seed and ranks no optimizer.

**Needed (R-H0a–c), for the draft.** Theory: Theorem 2.3 and §2.8 give G_D's role and null set, not the size of θ_max. Knowledge: as above. Closed: A2 closed its stall question without a cause (F14, F15, both preliminary); the draft checks `closed/INDEX.md` A2 rows before claiming not_tried.
