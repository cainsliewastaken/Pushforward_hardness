# Tb.u2.u1: what on CE puts the restricted rays' decrease at small Ritz values, and why ρ50 moves differently for the two groups when H is removed

Drafted by the theory expert's dispatcher fork (job 20261214-063806_Tb.u2.u1_draft_a5b3). Opened by `bs_optimizer/records/facts/tb_u2_ce64.json`, difference 2. Decided by derivation and saved output: no run, no code. Unaudited. Muon is a reference point; no ranking. HEAD 846700c2.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state: a stand-in. A Ritz value at degree k is a truncation.

## Restatement
Goal: the highest accuracy per flop, no bar. Tb.u2 found that on CE removing the output weighting H (arm `Hc`) leaves ρ50 = θ50/θ_max about unchanged for the Muon group (μ) and raises it for the aux group (a), by an amount that depends on k. This task asks what causes each of the three: the small Ritz values, the group difference, the dependence on k.

## Decision (R-H00)
Next decision: whether why CE's restricted decrease sits at small Ritz values gets a test of its own (one isolating the state's Jacobian), or not.
Precision: yes or no; for the group difference and the k dependence, which factor of h carries it.
Effort: small (arithmetic on one saved file and two short proofs; no run).
Result: **no test.** No decision reads the cause: Tb is done at (c) on both losses (`closed/INDEX.md`, row Tb), and no design takes a CG or Krylov iterate as its step (a fixed count acts as a damping input, `theory/THEORY.md` §2.8b).

## Needed? (R-H0a–c)
R-H0a theory: partly. The CG decrease is a quadrature over the Ritz values of (operator, right-hand side, count) (`theory/THEORY.md:218`, and Tb.u2's item 1), and two facts about H are proved below. No statement fixes how the spectrum of a network's Jacobian at a state is placed, or how g's energy is spread over it.
R-H0b knowledge: partly. DF86 has h at k = 250 and 1000 and Δ to 1000 (`knowledge/facts/DF86.md:18`); DF28 has the unconverged CE rays at smoke size (`knowledge/facts/DF28.md:11`). The absolute θ50 and θ_max of the two arms are in the saved output and in no fact.
R-H0c closed: not_tried. P7's held item is the convergence of a lagged operator, another operator and question.

## The premise (R-H0p)
"Removing H leaves ρ50 about unchanged" is a statement about a ratio of two eigenvalue readings, not about where the decrease sits in absolute terms: for μ, θ50 itself rises 343 times. And `Hc` is another problem, not the same problem with one factor removed: the right-hand side g = Ψ^⊤r/n is kept while the operator changes, so the output-space target the solve fits changes from H⁺r to r. So C2's "H is / is not the cause" is a reading convention, not a decomposition.

## Derivation
**1. H only lowers the operator [exact].** For a centred output vector v, v^⊤Hv = Var_p(v) ≤ (max v − min v)²/4 ≤ |v|²/2, and H = CHC with C the centring matrix. So H ⪯ ½C, hence G_x ⪯ ½G_x^C on each block x, and λ_j(G_x) ≤ ½λ_j(G_x^C) for every j. There is no matching lower bound without the smallest class probability.

**2. The two targets [exact].** With H, ½g^⊤G⁺g ≤ B = ½·mean(1/p_y − 1) (Tb.u2 item 2; 116 nats here). With C, the same projection argument gives ½g^⊤G_C⁺g ≤ ½·mean|r|² ≤ 1 (r sums to zero, |p − e_y|² ≤ 2). Measured: Δ_1000 is 8.70 and 8.50 with H, 0.0256 and 0.0249 with `Hc`, at residuals 0.003–0.07, so neither is a converged value.

**3. h splits into two factors [identity].** h = (θ50^Hc/θ50^H) / (θ_max^Hc/θ_max^H). Read from `$SCRATCH/hn_logs/bso_Tbu2/ce64/results.json` (md5 d4ba40c4c0122e867d03bc5526c9bd8b; CE, state 150, N = 64, seed 5; 1 seed, preliminary; post hoc). θ_max is the same from k = 32 to 1000 in all four solves: H 6.621 (μ), 0.8144 (a); `Hc` 2170 (μ), 58.07 (a); ratios **327.8 (μ), 71.3 (a)**.

| group | k | Δ (H) | θ50 (H) | θ50 (`Hc`) | θ50 ratio | h |
|---|---|---|---|---|---|---|
| μ | 64 | 3.03 | 6.46e-4 | 0.223 | 345 | 1.05 |
| μ | 128 | 4.98 | 1.29e-4 | 0.0501 | 387 | 1.18 |
| μ | 250 | 6.45 | 1.87e-4 | 0.0642 | 343 | 1.05 |
| μ | 500 | 7.71 | 4.73e-5 | 0.0391 | 827 | 2.52 |
| μ | 1000 | 8.70 | 5.23e-5 | 0.0288 | 551 | 1.68 |
| a | 64 | 3.68 | 1.06e-4 | 0.0268 | 254 | 3.56 |
| a | 128 | 5.29 | 3.21e-5 | 0.0334 | 1038 | 14.6 |
| a | 250 | 6.72 | 4.82e-5 | 0.0297 | 616 | 8.64 |
| a | 500 | 7.90 | 2.76e-5 | 0.0281 | 1018 | 14.3 |
| a | 1000 | 8.50 | 1.94e-5 | 0.0284 | 1459 | 20.5 |

**4. The group difference.** At k = 250, h_a/h_μ = 8.25 = 4.60 (θ_max ratios, 327.8/71.3) × 1.80 (θ50 ratios, 616/343). At k = 1000, 12.2 = 4.60 × 2.65. So **the larger part of the difference is the normaliser**: removing H raises the largest Ritz value of the μ block 4.6 times more than that of the a block, while the half-decrease point's factors differ less (616 and 343 at k = 250). Why the two blocks' top values respond so differently is not derived.

**5. The dependence on k.** θ_max does not move, so h(k) moves only through θ50, the point that halves Δ_k, the k-th iterate's own decrease. For a, `Hc`'s θ50 stays in 0.027–0.033 from k = 64 while H's falls 5.4 times as Δ_k grows from 3.68 to 8.50. So **the k dependence of h_a is the H solve not being converged**: each k halves a different total. No converged h is read, and none is bounded. μ depends on k too (1.05 at 250, 2.52 at 500, 1.68 at 1000), inside C2's "h ≤ 3".

**6. The small Ritz values themselves: not answered [open].** `Hc` is the CE state's Jacobian under the unit output metric, with the same g, and it already has half its decrease at 1.3e-5 (μ) and 4.9e-4 (a) of θ_max at k = 1000. So a small relative position occurs without H. What in Ψ, or in where g lies, produces it is not decided by any statement or saved reading. Tb.u2's planned `tb_u2_mse64` gives ρ50 of the MSE state's operator; then ρ50(CE, `Hc`)/ρ50(MSE) = h·q is arithmetic on two saved files. It compares two states, trajectories, targets and output layers, so it would not isolate a property either. No run is asked here.

## Reading rule
- Recorded as exact: items 1–3's inequalities and identity. Recorded as preliminary, post hoc readings (1 seed, one state, N = 64): the table, items 4 and 5.
- DF86's numbers are unchanged. Its wording that the aux value depends on k is extended: both groups' values do.
- h is not read as the share of CE's slow convergence due to H.
- Revive: (T1) a design contract uses an iterative (CG or Krylov) or preconditioned solve on a block operator on CE and needs what limits its convergence; (T2) a design contract chooses the output metric of its operator on CE (H against another). Then the reading is made on that design's operator and state.

## Done means
This note is signed; Tb.u2.u1 closes from the saved output; the knowledge record takes the table, items 4–5 and "the cause of the small Ritz values is open" beside DF86. No THEORY.md change. No run, no code.

## Predictions
None: no run; every number above is post hoc.

## Lookups
Theory relied on: §2.8b item 1, Lemma 4.11; Tb.u2 items 1–2 (`theory/inbox/Tb.u2.md`). Items 1–3 here are proved in place. Facts: DF86, DF28 (1 seed, preliminary). Saved output: the results file named in item 3. Tried before: Tb.u2 (measured h, did not separate the factors), Tb.u2.m1 (what the count must make stable; another question), A1.u1 (CG-64's direction; not taken as a target). Movement history: a new split of h from saved output; no stuck loop.
