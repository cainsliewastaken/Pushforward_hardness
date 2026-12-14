# Tb.u2.u3: why is the restricted rays' order-1 decrease at k = 250 smaller at N = 1024 than at N = 64?

Drafted by the theory expert's dispatcher fork (job 20261214-115839_Tb.u2.u3_draft_b9e7). Opened by `bs_optimizer/records/facts/tb_u2_ce1024.json`, difference 2. Decided by derivation and saved output: no run, no code. Unaudited. Muon is a reference point; no ranking. HEAD f832cbbd.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state: a stand-in. D is the set of N sequences that builds both the operator G_D and the right-hand side g_D.

## Restatement
Goal: the highest accuracy per flop, no bar. At state 150 of published Muon on CE, Tb.u2's block-restricted CG has a smaller order-1 decrease Δ_250 at N = 1024 than at N = 64, by 8.14x (Muon group, μ) and 6.36x (aux group, a), and a larger ρ50, by 2.55x and 1.10x. This task asks why.

## Decision (R-H00)
Next decision: whether the dependence on N gets a test of its own (the N = 64 and N = 1024 solutions scored on sequences that built neither), or not.
Precision: yes or no; for the cause, the sign of the N dependence.
Effort: small (two short proofs and arithmetic on saved logs; no run).
Result: **no test.** No decision reads the dependence: Tb is done at (c) (`closed/INDEX.md`, row Tb), its restricted-ray fraction is not read (same file, row Tb.u2.m1), and no design takes a CG iterate as its step.

## Needed? (R-H0a–c)
R-H0a theory: partly. A CG-k arm's object is (G_O, r, k) (`theory/THEORY.md:225`) and the loss gradient over D lies in range(G_D) (`theory/THEORY.md:451`). No statement there says how the order-1 decrease depends on the data set; items 1–2 below are proved here.
R-H0b knowledge: partly. The two sizes are measured and compared (`knowledge/facts/DF104.md:20`, `knowledge/facts/DF86.md:10`); that fact records that no test separates the part due to the size of D.
R-H0c closed: not_tried. No row of closed/ asks how a solve's value depends on N.

## The premise (R-H0p)
- "The same state" fixes θ, not the problem: G_D and g_D both change with D. These are two order-1 problems, not one problem at two precisions.
- Δ_k is the value of D's own quadratic model at D's own iterate. It is not a decrease of a loss: at N = 64, Δ_250 (6.45, 6.72) exceeds the loss on D (2.83).
- ρ50 = θ50/θ_max, and θ50 halves the arm's own Δ_k. θ_max barely moves with N (6.621 to 6.591 on μ, 0.8144 to 0.7636 on a), so the ρ50 ratios are mostly θ50 ratios (2.53 and 1.04) between halves of different totals, read at Krylov degree 250. They are not a comparison of two spectra.
- 8.14x and 6.36x are ratios of two unconverged iterates.

## Derivation
Write Δ*(D) = sup_u [−g_D^⊤u − ½u^⊤G_D u] = ½g_D^⊤G_D^+g_D, the converged order-1 decrease of one block.

**1. Pooling cannot raise the value above the parts' average [exact].** Δ* is a supremum of functions affine in (g, G), so it is convex in the pair. G_D and g_D are means over sequences. So for D split into m disjoint sets D_j of equal size, Δ*(D) ≤ (1/m) Σ_j Δ*(D_j). Each value is finite (`theory/THEORY.md:451`).

**2. The expected value does not increase with N [exact; independent sequences from one law].** (g, G) on N+1 sequences is the mean of the N+1 leave-one-out pairs. By convexity and exchangeability, E Δ*(N+1) ≤ E Δ*(N). Also E Δ*(N) ≥ Δ*_pop, the value with the population g and G, since a supremum of an expectation is at most the expectation of the supremum. Both hold for every fixed subspace of u chosen without D. They do not hold by this argument for a CG-k iterate, whose Krylov space is built from D; for it only Δ_k(D) ≤ Δ*(D) is used.

So the in-sample converged value carries a part that fits D's own sequences, which in expectation falls as N grows. The measured sign agrees. It is one draw at each size (both seed 31001; `ys.draw` of 64 is not shown here to be a subset of the draw of 1024), and it is read on iterates, so items 1–2 are not tested by it and do not give the factor.

**3. What the saved output adds [readings; 1 seed, one state, preliminary, post hoc].** Δ(N = 64)/Δ(N = 1024) at equal count, from `$SCRATCH/hn_logs/node/tb_u2_ce64.log` and `tb_u2_ce1024.log`:

| solve | k = 32 | 64 | 128 | 250 |
|---|---|---|---|---|
| H μ | 5.28 | 6.19 | 7.31 | 8.14 |
| H a | 4.69 | 5.36 | 5.93 | 6.36 |
| Hc μ | 4.43 | 5.14 | 5.86 | 6.30 |
| Hc a | 3.06 | 3.25 | 3.36 | 3.40 |

- The ratio is large already at k = 32 and grows with k. It is not only a matter of the small Ritz values that late counts reach.
- `Hc` (H replaced by the centring matrix; another problem, not a step) on a is near its limit at both sizes (residual 0.0028 at N = 64, k = 1000; 0.0059 at N = 1024, k = 250), and its ratio is still 3.40 at k = 250. For that problem the fall with N does not come from the count.
- For arm H the converged values are bounded below by the iterates (8.70 and 8.50 at N = 64, k = 1000; 0.792 and 1.057 at N = 1024, k = 250) and above only by B (116 and 258). So the ratio of the converged values is not known from either side.

**4. Not answered [open].** How much of the N = 64 value is fit of D's sequences, and how much the factor owes to the count, is not decided. It needs each iterate's value on sequences that did not build it, ½-quadratic of that set, and no vector was saved (`knowledge/ASSETS.md:325`, `:327`). The line-search F readings of the rays (`knowledge/facts/DF28.md`, `knowledge/facts/DF70.md`) are real-loss values at capped scales on two different F sets; they are not paired and are not read here.

## Reading rule
- Exact: items 1–2. Preliminary readings: the table and its three notes.
- 8.14x and 6.36x are not read as the share of the N = 64 decrease that is overfit.
- Revive: a design contract chooses the number of sequences that build its operator or its right-hand side, or reads an in-sample Φ₁ value as the worth of a solution. It then scores that solution on sequences that did not build it.

## Done means
This note is signed; Tb.u2.u3 closes from the saved output. THEORY §2.8b takes items 1–2 as a bullet; the knowledge record takes item 3 beside DF104. No run, no code.

## Predictions
None: no run; every number above is post hoc.

## Lookups
Theory relied on: Lemma 4.11 (hypotheses hold: finite logits, gradient and operator on the same D), Theorem 2.3; items 1–2 are proved here (convexity of a supremum of affine functions). Facts: DF86, DF104, DF28, DF70 (1 seed, preliminary). Saved output: the two logs of item 3 (`bso_Tbu2/ce64`, `ce1024`). Tried before: Tb.u2 (measured both sizes, separated nothing), Tb.u2.u1 (the split of h at N = 64; another question). Movement history: a new reading of saved output; no stuck loop.
