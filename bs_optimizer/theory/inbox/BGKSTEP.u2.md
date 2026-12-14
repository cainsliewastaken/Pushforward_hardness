# BGKSTEP.u2: why the fixed-gain arm's carried prior shrinks from norm 31.3 to 1.84 over t = 30–100 while the pooled-gain arm's stays 11.5–24.6

Drafted by the theory expert's dispatcher fork (job 20261214-065246_BGKSTEP.u2_draft_7060). Opened by difference 2 of `bs_optimizer/records/facts/bgkstep_mse_a12.json` (DF88, Open 2). Part 1 is decided from the saved states and step logs. Part 2 is one small read-only run at the saved states. Unaudited.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

A1 = fixed gain 0.1; A2 = pooled gain ppool; MSE, seed 5, one run. m⁻ = carried (transported) prior entering step t; x̂ = step t's training-batch gradient reading; ν = x̂ − m⁻; ḡ = the training loss's mean gradient at θ_t over fresh batches. All norms Euclidean (SOAP's basis change is orthogonal).

## Decision (R-H00)
Next decision: whether the diagonal order-1 transport of the carried prior goes to theory now as a per-step cause at these states, or the shrink needs no change to the memory.
Precision: the sign of ⟨m⁻, ḡ⟩ at A1's t = 100 state at 2 standard errors.
Effort: small (one read-only script, about 3 min of GPU).
Result so far (part 1): the 17× is the product of a 1.9× fall of the reading's norm and an 8.9× fall of |m⁻|/|x̂|. Whether the second is batch noise or a prior that opposes the gradient is not decided by the saved output.

## Needed? (R-H0a–c)
R-H0a theory: partly. The transport and its consequence after a partial step are stated (bs_optimizer/theory/THEORY.md:138, bs_optimizer/theory/THEORY.md:259, bs_optimizer/theory/THEORY.md:268). No statement says how the diagonal stand-in's error acts on the prior over steps (bs_optimizer/theory/THEORY.md:9).
R-H0b knowledge: partly. The norms are recorded and their cause is recorded open (bs_optimizer/knowledge/facts/DF88.md:27, bs_optimizer/knowledge/facts/DF88.md:33). Why the carried prior points uphill on fresh data is recorded with no task testing it, on CE states (bs_optimizer/knowledge/SUMMARY.md:86). Nothing reads ḡ at BGKSTEP's states.
R-H0c closed: not tried. CR56 (on hold, not closed) is the nearest: it compares the transported and carried priors at BGPRIOR's states, not at these.

## The premise (R-H0p)
The two arms differ in the gain, and by it in θ_t, the basis and the scale η. Nothing says their priors should have the same norm. With a transported prior a step removes part of the carried mean (THEORY.md:138), so a smaller |m⁻| is not by itself a fault. The item asks for the cause, and it is a gap in what has been read, not a theory fault.

## Part 1a: the prior's recursion in the code [exact on range(λ) between basis refreshes; at a refresh the λ entries are permuted, not rotated: a truncation]
Both arms run `prec=gn`, `trans=gnd` (bench/oh1.py): m_t = (1−g_t) m⁻_t + g_t x̂_t, d_t = −η_t λ⁺ m_t, T_t = λ d_t, with the λ that formed d_t. Hence

m⁻_{t+1} = (1−η_t) m_t = (1−η_t) [(1−g_t) m⁻_t + g_t x̂_t].

For constant g, η and one repeated reading x the fixed point is m⁻ = s x, s = g(1−η)/(1−(1−g)(1−η)). The window is about 1/(1−(1−g)(1−η)) steps. A1 has g_t → 0.1; its η_t is the cap (90 of 99 steps), a root-test estimate, never R. The part of m⁻ outside range(λ), which T does not move, is at most 0.004 of |m⁻| at the saved states.

## Part 1b: the saved states (CPU read of `states_A{1,2}/state_t*.pt`, keys mm, nu, lam, g, step; post hoc, preliminary, one batch per state)

| arm, t | \|m⁻\| | \|x̂\| | \|m⁻\|/\|x̂\| | cos(m⁻, x̂) | η | g | s |
|---|---|---|---|---|---|---|---|
| A1 30 | 31.32 | 31.2 | 1.00 | +0.96 | 0.00072 | 0.105 | 0.99 |
| A1 60 | 16.04 | 14.81 | 1.08 | +0.72 | 0.0086 | 0.100 | 0.92 |
| A1 80 | 3.635 | 12.82 | 0.28 | +0.04 | 0.046 | 0.100 | 0.68 |
| A1 100 | 1.844 | 16.30 | 0.11 | −0.52 | 0.098 | 0.100 | 0.48 |
| A2 30 | 24.61 | 22.79 | 1.08 | +0.93 | 0.0025 | 0.613 | 1.00 |
| A2 100 | 14.40 | 20.10 | 0.72 | −0.29 | 0.0075 | 0.651 | 0.99 |

- A1: 31.32/1.844 = 17.0 = 1.91 (reading's norm) × 8.9 (|m⁻|/|x̂|). Of the 8.9, the transport's factor s gives 0.99/0.48 = 2.1 if the window's readings were one vector [constant g, η: a truncation; η rises within the window]. The other factor, about 4, is that the readings in the window are not one vector.
- A2: η stays at or below 0.024 and g is about 0.6, so s is about 1 and m⁻ is close to the last one or two readings; |m⁻|/|x̂| stays of order 1 and |m⁻| follows |x̂|.
- cos(m⁻, x̂) < 0 at A1 t = 90, 100 is one batch. |ν| is at least |x̂| there. It can be batch noise, or the step moved the gradient further than λ d says (in a mode where η times the true curvature over λ exceeds 1 the gradient changes sign, THEORY.md:138). The two are not separated: consecutive readings were not saved.
- α_t (the prior in the G̃⁺ metric on the xsep sequences) is positive at all but one A1 step. It weights stiff directions down and is not this cosine.

## Part 2: the run
New script `bench/bgk_prior.py` with wrapper `bench/run_bgkprior.sh`, read-only on the saved states. For (A1, t = 30, 60, 80, 100) and (A2, t = 30, 100): at θ = the state's `theta`, take N = 64 fresh training batches of 32 (generator seeds 52000 + j, the same sets for every state; no row may be in `train_hashes.pt`, else stop), the gradient g_j of `ys.loss_fn(ys.fwd(θ, x_j), y_j)` as oh1.py takes it. Print per state: c = ⟨m⁻, mean_j g_j⟩ with its SE (sd of ⟨m⁻, g_j⟩ over √N); |ḡ|² = |mean g_j|² − (1/(N(N−1))) Σ_j |g_j − mean|² ; |ḡ| (or "not resolved" if |ḡ|² ≤ 0); c/(|m⁻| |ḡ|); median |g_j|; the saved |x̂| beside it. m⁻ is the state's `m_weight`. Check line: |m_weight| equals |mm| to 1e-6 relative. No parameter or memory is updated. No held-out set is read.

Rows, at A1 t = 100:
- R1, c < −2 SE: the transported prior opposes the gradient at its own state. The diagonal order-1 transport goes to theory as a per-step cause, and CR56's transport test is named as its MSE counterpart.
- R2, c > +2 SE: the prior agrees with the gradient; the negative saved cosine was batch noise. The shrink is the gradient's fall, the transport and the averaging of noisy readings. No memory change from this item.
- R3, |c| ≤ 2 SE: not separated. Record |ḡ| and close with that.

## Done means
The run prints the six rows and one of R1–R3 is applied. Part 1 and the row go to knowledge as preliminary (one run, one seed) and as this difference's cover. A theory statement is written only if R1 holds. No statement about the loss or about later steps.

## Predictions
Made after part 1's single-batch numbers, before any fresh-batch reading.
- A1 t = 100: R1, cos(m⁻, ḡ) in [−0.8, 0).
- A1 t = 30: cos(m⁻, ḡ) ≥ 0.8.
- A1: |ḡ_30|/|ḡ_100| ≥ 1.5 where both are resolved.
- A2 t = 100: c > 0 (its η is 13 times smaller than A1's, so its negative saved cosine is noise).

## Lookups
Theory relied on: Scope; Theorem 2.1 and its memory consequence; Theorems 3.2, 3.7 (model; not used for a claim). Facts: DF88, DF2, DF82 (preliminary). Code: bench/oh1.py (transport and gain branches), bench/bgk_run.py (saved keys). Assets: `$SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/out/`. Closed: CR56 (on hold). Movement history: a new item.
