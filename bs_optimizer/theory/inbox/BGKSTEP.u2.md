# BGKSTEP.u2: why the fixed-gain arm's carried prior shrinks from norm 31.3 to 1.84 over t = 30–100 while the pooled-gain arm's stays 11.5–24.6

Drafted by the theory expert's dispatcher fork (job 20261214-065246_BGKSTEP.u2_draft_7060); revised for active.1–3, closed.1, closed.2, knowledge.1 (job 20261214-071157_BGKSTEP.u2_revise_a408). Opened by difference 2 of `bs_optimizer/records/facts/bgkstep_mse_a12.json` (DF88, Open 2). Decided from the saved states and step logs; no run of its own. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

A1 = fixed gain 0.1; A2 = pooled gain ppool; MSE, seed 5, one run (`$SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/`, code commit 2515e662). m⁻ = carried (transported) prior entering step t; x̂ = step t's training-batch gradient reading; ν = x̂ − m⁻; ḡ_F = the mean gradient at θ_t on fresh sequences F. Norms are Euclidean (SOAP's basis change is orthogonal).

## Decision (R-H00)
Next decision: whether the diagonal order-1 transport of the carried prior goes to theory now as a per-step cause of A1's shrink. **Not from this item: no memory change and no theory task now.** The saved output does not identify the cause.
Precision: the sign of the prior's product with a fresh gradient at A1's states, at 2 standard errors. The planned reading α_F = ḡ_F · G̃⁺m⁻ gives it in the step's own metric.
Effort: small (reading of saved states; no run here).
Result (part 1; post hoc, preliminary, one seed): the 17× is a 1.9× fall of the reading's norm times an 8.9× fall of |m⁻|/|x̂|. Of the 8.9, the transport's factor accounts for 2.1 under constant g and η. The remaining factor, about 4, is a residual not attributed to a cause.

## Needed? (R-H0a–c)
R-H0a theory: partly. The transport and its consequence after a partial step are stated (bs_optimizer/theory/THEORY.md:138, bs_optimizer/theory/THEORY.md:259, bs_optimizer/theory/THEORY.md:268). No statement says how the diagonal stand-in's error acts on the prior over steps (bs_optimizer/theory/THEORY.md:9).
R-H0b knowledge: partly. The norms are recorded and their cause is recorded open (bs_optimizer/knowledge/facts/DF88.md:27, bs_optimizer/knowledge/facts/DF88.md:33). The sign of the prior's product with a fresh gradient is read on CE states only, with its cause recorded open (bs_optimizer/knowledge/SUMMARY.md:86). The same reading on these MSE states is planned and not run (below).
R-H0c closed: not tried. CR56 was held and is reopened (bs_optimizer/records/closed/bgprior-align-CR56.json) as CR56.r1 (bs_optimizer/active/inbox/2026-12-14_CR56.r1.md), CE states, not run.

## Planned work that reads these states (not run)
- BGKSTEP's labels `bgkstep_mse_read_a1` and `_a2` (bench/bgk_read.py:90, bench/bgk_read.py:95): α_F with a per-sequence SE over 2048 fresh sequences at every saved state t = 10…100 of A1 and A2. This covers A1 t = 30, 60, 80, 100 and A2 t = 30, 100.
- BGPRIOR's `bgprior_align_mse` (OH1 v4 MSE arm 1 = A2, k = 100, 300) and the conditional `bgprior_align_mse_a2` (arm 2 = A1, k = 100), bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md.
- CR56.r1's method (the same prior rebuilt on fresh batches; full against diagonal transport) is what separates seen-batch reading from transport. It is written for CE; its MSE states are a later task.

The first draft's own run (the unweighted product ⟨m⁻, ḡ⟩ on 64 fresh batches) is dropped. The step is −G̃⁺m⁻, so α_F is the sign that bears on the loss. The unweighted product and |ḡ| could say more about the norm, but no sign of either would change the decision above, since neither names a cause.

## The premise (R-H0p)
The two arms differ in the gain, and by it in θ_t, the basis and the scale η. Nothing says their priors should have the same norm. With a transported prior a step removes part of the carried mean (THEORY.md:138), so a smaller |m⁻| is not by itself a fault. The item asks for the cause, and it is a gap in what has been read, not a theory fault.

## Part 1a: the prior's recursion in the code [exact on range(λ) between basis refreshes; at a refresh the λ entries are permuted, not rotated: a truncation]
Both arms run `prec=gn`, `trans=gnd` (bench/oh1.py): m_t = (1−g_t) m⁻_t + g_t x̂_t, d_t = −η_t λ⁺ m_t, T_t = λ d_t, with the λ that formed d_t. Hence

m⁻_{t+1} = (1−η_t) m_t = (1−η_t) [(1−g_t) m⁻_t + g_t x̂_t].

For constant g, η and one repeated reading x the fixed point is m⁻ = s x, s = g(1−η)/(1−(1−g)(1−η)). The window is about 1/(1−(1−g)(1−η)) steps. A1 has g_t → 0.1; its η_t is the cap (90 of 99 steps), a root-test estimate, never R.

## Part 1b: the saved states (CPU read of `out/states_A{1,2}/state_t*.pt`, keys mm, nu, lam, g, step; script not saved; post hoc, preliminary, one batch per state)

| arm, t | \|m⁻\| | \|x̂\| | \|m⁻\|/\|x̂\| | cos(m⁻, x̂) | η | g (A2: mean over tensors) | s |
|---|---|---|---|---|---|---|---|
| A1 30 | 31.32 | 31.2 | 1.00 | +0.96 | 0.00072 | 0.105 | 0.99 |
| A1 60 | 16.04 | 14.81 | 1.08 | +0.72 | 0.0086 | 0.100 | 0.92 |
| A1 80 | 3.635 | 12.82 | 0.28 | +0.04 | 0.046 | 0.100 | 0.68 |
| A1 100 | 1.844 | 16.30 | 0.11 | −0.52 | 0.098 | 0.100 | 0.48 |
| A2 30 | 24.61 | 22.79 | 1.08 | +0.93 | 0.0025 | 0.613 | 1.00 |
| A2 100 | 14.40 | 20.10 | 0.72 | −0.29 | 0.0075 | 0.651 | 0.99 |

- A1: 31.32/1.844 = 17.0 = 1.91 (reading's norm) × 8.9 (|m⁻|/|x̂|). Of the 8.9, the transport's factor s gives 0.99/0.48 = 2.1 if the window's readings were one vector [constant g, η: a truncation; η rises within the window]. The rest, about 4, means the readings in the window do not add as one vector; why is not read.
- A2: η stays at or below 0.024 and the mean g is about 0.6 (per-tensor gains range from near 0 to near 0.9), so s at the mean gain is about 1 and |m⁻|/|x̂| stays of order 1.
- cos(m⁻, x̂) < 0 at A1 t = 90, 100 is one batch. It can be batch noise, or the step moved the gradient further than λ d says (in a weight-basis direction of SOAP's basis where η times the true curvature over λ exceeds 1 the gradient changes sign, THEORY.md:138). The two are not separated: consecutive readings were not saved.
- The per-step proxy α_t (the prior in the G̃⁺ metric on the step's xsep sequences, `out/steps_A1.json`) is 355, 209, 24, 6.0, 2.2 at t = 30, 60, 80, 90, 100 and negative at one step (97). It weights stiff directions down, is not the cosine above, and has no SE.

## Rows for the planned α_F (applied when `bgkstep_mse_read_a1` lands; read at A1 t = 80, 90, 100)
- α_F + 2 SE < 0 at any of the three: the carried prior has a negative product with the fresh mean gradient there. **The cause is not identified**: trained-on batches read at older weights (Lemma 3.5(3), open), averaging over steps, the transport and the previous step's scale can each give it. The read that separates them is CR56.r1's method on these MSE states; it is opened then.
- α_F − 2 SE > 0 at all three: the prior is not uphill in the step's metric there. Nothing is said about batch noise against a gradient that moved between steps, and the factor of about 4 stays unexplained.
- Otherwise: not resolved.

No row ends the difference. α_F reads direction, not norm.

## Held, and what settles it
DF88's Open (2) stays open for the factor of about 4 and, until α_F lands, for the sign. Settled or reopened by: (a) `bgkstep_mse_read_a1`/`_a2` (the sign); (b) a replay of the two arms that saves x̂ and m⁻ at every step of a window, which splits the residual into reading-to-reading change and noise (not asked now: no design decision reads it); (c) a second seed. It opens as a task if a signed design contract sets the gain, the memory's window or the transport order from the prior's norm, or if (a) gives the first row.

## Done means
Signed, the item closes as decided from the saved output. Part 1 goes to knowledge as preliminary (one run, one seed) and covers the factors 1.9 and 2.1 only; the factor of about 4 is recorded as a residual, held as above. No statement about the loss or about later steps.

## Predictions (prose; no run in this contract)
Made after part 1 and the per-step α_t, before any fresh-sequence reading.
- α_F at A1 t = 80, 90, 100 is positive, as the per-step proxy is (second row).

## Lookups
Theory relied on: Scope; Theorem 2.1 and its memory consequence; Theorem 3.2; Lemma 3.5(3). Facts: DF88, DF2, DF82 (preliminary). Code: bench/oh1.py (transport and gain branches), bench/bgk_run.py (saved keys), bench/bgk_read.py (α). Assets: `$SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/out/`. Planned: BGKSTEP rev 6, BGPRIOR rev 5, CR56.r1. Movement history: a new item.
