# Tb.u2.u3.u1: why does the restricted decrease fall with N by a factor several times larger on CE than on MSE?

Drafted by the theory expert's dispatcher fork (job 20261214-125328_Tb.u2.u3.u1_draft_dd15). Opened by `bs_optimizer/records/facts/tb_u2_mse1024.json`, difference 1. Decided by derivation and saved output: no run, no code. Unaudited. Muon is a reference point; no ranking. HEAD fd184577.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Everything here is about Φ₁ (order 1, R dropped, kernel at θ) at one state per loss: a stand-in. D is the set of N sequences that builds both G_D and g_D.

## Restatement
Goal: the highest accuracy per flop, no bar. At state 150 of published Muon, the block-restricted CG decrease Δ_250 falls from N = 64 to N = 1024 by 8.14x (Muon group, μ) and 6.36x (aux group, a) on CE, and by 1.87x and 1.59x on MSE. This task asks why CE's factor is the larger.

## Decision (R-H00)
Next decision: whether the label noise of the two losses gets a test as the cause of the CE and MSE difference (the CE solve with g built from the model's target distribution in place of sampled labels), or not.
Precision: yes or no; for the cause, which part of the in-sample value falls with N.
Effort: small (one identity per loss and arithmetic on saved output; no run).
Result: **no test.** No decision reads the factor: Tb is done at (c) (`closed/INDEX.md`, row Tb) and no design takes a CG iterate as its step (`theory/THEORY.md` §2.8b).

## Needed? (R-H0a–c)
R-H0a theory: partly. The loss gradient over D lies in range(G_D) (`bs_optimizer/theory/THEORY.md:452`) and a CG-k object is (G_O, r, k) (`bs_optimizer/theory/THEORY.md:216`). No statement there splits the in-sample value of a solve into a signal part and a label-noise part.
R-H0b knowledge: partly. Both factors are measured and the difference is recorded as open (`bs_optimizer/knowledge/facts/DF114.md:18`, `bs_optimizer/knowledge/facts/DF104.md:20`).
R-H0c closed: not_tried. No row of closed/ asks it. Tb.u2.u3 (`theory/inbox/Tb.u2.u3.md`, items 1–2) gives the sign of the fall for the converged value, for either loss, and no factor.

## The premise (R-H0p)
- The two factors compare iterates at k = 250. On MSE these are near their limit (Δ changes by 0.0012 and 0.00015 of itself from 500 to 1000 iterations at N = 64, DF90); on CE they are not (0.114, 0.071, DF86).
- For the converged values Δ*, MSE has a bound [exact]: Δ*(D) ≤ loss_D. With the iterates at N = 1024 as lower bounds, Δ*(64)/Δ*(1024) ≤ 10.9762/3.809512 = 2.88 (μ) and 10.9762/2.959538 = 3.71 (a). CE's converged ratio is not known from either side (Tb.u2.u3, item 3). So "CE falls by the larger factor" is shown for the iterates at 250, not for the converged values.

## Derivation
Notation: n = N·T positions; G_D = (1/n)Σ Ψ^⊤HΨ and g_D = (1/n)Σ Ψ^⊤r over them, Ψ the block's Jacobian, r = ∂loss/∂z; Δ* = ½g_D^⊤G_D^+g_D.

**1. MSE [exact; the draw's noise taken as independent of the inputs, mean 0, covariance σ²I].** The target is the teacher's output plus noise of sd σ = 0.1 per output (`bench/yardstick_seq.py`, `draw`). So r = r_sig − ε, H = I, and G_D depends on the inputs X only. The projection identity gives
E[Δ*(D) | X] = ½ḡ^⊤G_D^+ḡ + σ² rank(G_D)/(2n), ḡ = E[g_D | X].
rank(G_D) ≤ P_block = 55296 (μ), 26848 (a). So the label-noise part is at most 0.135 and 0.066 nats in expectation at N = 64 (0.0084, 0.0041 at N = 1024). Against the measured fall of the iterate, 7.105 → 3.810 (μ) and 4.718 → 2.960 (a), and Δ*(64) ≥ 7.157 and 4.730, it is under 2 %. In expectation, MSE's fall with N is in the signal term, that is from which inputs are in D.

**2. CE [exact for a weight W fixed without reference to D].** The target is one token drawn from the teacher's distribution q at each position, and r = p − e_y. Split g_D = g_q + ξ, g_q = (1/n)ΣΨ^⊤(p − q), ξ = (1/n)ΣΨ^⊤(q − e_y). Ψ and p at a position depend on the tokens up to it (causal mask), so the terms of ξ are martingale differences and
E ξ^⊤Wξ = tr(W Ḡ_q)/n, Ḡ_q = the mean per position of E Ψ^⊤H_qΨ, H_q = diag q − qq^⊤.
**[model: q = p, at W = Ḡ^+]** Then Ḡ_q = Ḡ and E ½ξ^⊤Ḡ^+ξ = rank(Ḡ)/(2n). With the same weight, item 1's MSE noise term is σ² rank/(2n). Per direction and position, the label noise is 1 on CE and 0.01 on MSE, because CE's output metric is the covariance of its own labels and MSE's noise is small against its unit metric.
This is not exact for Δ*(D) on CE: the inputs of D are the labels of the positions before them, so G_D^+ is not independent of ξ. q = p is not shown at this state.

**3. What it suggests [reading; not tested].** A label-noise part of size up to P_block/(2n) is 13.5 (μ) and 6.6 (a) nats at N = 64 and 0.84 and 0.41 at N = 1024, falling as 1/N (a factor 16). That is the size of CE's values (Δ_1000 = 8.70, 8.50 at N = 64; Δ_250 = 0.79, 1.06 at N = 1024), and on MSE the same count is 0.01 of it. So label noise fitted by D's own quadratic model is a candidate for CE's larger factor. It is not shown: P_block bounds the rank and is not the rank, q = p is assumed, the CG iterates do not reach the converged value, and the CE solve was not split.

**4. Not answered [open].** How much of CE's factor is label noise, how much is D's inputs and how much is the count. It would take the CE solve at both N with g_D replaced by g_q (needs the teacher's q on D; same operator), which removes ξ exactly.

## Reading rule
- Exact: the bound of the premise, item 1, the identity of item 2. Model: item 2's rank/(2n). Reading: item 3 (1 seed, one state per loss, one draw of D per size, post hoc).
- Item 3 is not read as "CE's N = 64 decrease is noise fit".
- Revive: Tb.u2.u3's trigger, unchanged: a design contract chooses the number of sequences that build its operator or its right-hand side, or reads an in-sample Φ₁ value as the worth of a solution. On CE it then scores on sequences that did not build the solution, or splits g as in item 4.

## Done means
This note is signed; Tb.u2.u3.u1 closes from the saved output. THEORY §2.8b takes the premise bound and items 1–2 as a bullet; the knowledge record takes item 3 beside DF114, as a candidate. No run, no code.

## Predictions
None: no run; every number above is post hoc.

## Lookups
Theory relied on: Lemma 4.11; the projection identity for least squares (quoted); items 1–2 proved here (second moments; martingale orthogonality). Lemma 5.6 and Theorem 5.7 give the expected decrease against the data read under the exact operator, another quantity than the in-sample value of D's own model. Facts: DF86, DF90, DF104, DF114 (1 seed, preliminary). Saved output: `$SCRATCH/hn_logs/bso_Tbu2/{ce64,ce1024,mse64,mse1024}/results.json` (md5 d4ba40c4, 31b413cf, b6e14ade, 6699f318); block lists from their `groups` key; code `bench/yardstick_seq.py` (md5 4e4526aa). Tried before: Tb.u2 (measured), Tb.u2.u3 (sign of the fall). Movement history: a new identity and arithmetic on saved output; no stuck loop.
