# D4MSE.m1.u3: does the 20 % margin of the loss-weighted gain over the pooled gain need a further measurement?

Drafted by a dispatcher fork of the theory expert (job 20261214-103724_D4MSE.m1.u3_draft_60eb, HEAD 2760cefd). Opened by difference 1 of records/facts/d4mse_own_s5.json. Parent contract: active/inbox/2026-12-14_D4MSE.m1.md (md5 9ad6de85). A derivation on saved output: no run, no code change.

Why question: on squared error, with each arm at its own batch line scale, A3s − A2s is 0.23, 0.08 and 0.28 of A2s's decrease at k = 300, 500, 550, and D4MSE.m1's 20 % rule is indeterminate at all three (knowledge DF93). Is more data (states, a larger D, a seed) worth running to decide it?

## Decision (R-H00)
Next decision: whether the 20 % margin is measured further before a squared-error memory-gain design is written, that is, whether any design choice depends on which side of 0.2 this ratio lies.
Precision: a yes or no on that dependence, from the theory's per-flop rule and from what the two arms are.
Effort: small (a derivation on saved output; no run).
Stop: after this derivation. No new state, seed or D.

## Needed? (R-H0a–c)
R-H0a theory: partly. theory/THEORY.md L408 (Theorem 4.9(5)) gives the order-1 gain target of a preconditioned step at a fixed predictable scale; L419 allows the weighted gain as a labelled design choice; L564 (Proposition 5.11) decides an addition by δΔ/δc against Δ/c. None of them says what margin over the pooled gain a weighted gain needs, and none solves gain and scale jointly.
R-H0b knowledge: partly. knowledge/facts/DF93.md L37 has the three ratios, L39 the rule's z' and SE, L43 the open item. The margin is not decided; no other saved output reads the two arms at their own scales on squared error.
R-H0c closed: not_tried (closed/INDEX.md has no entry on this margin; OH5 is a several-step hold on another question).
R-H0b products: reused: $SCRATCH/hn_logs/bso_D4/own_mse_r1/results.json (md5 f024ffe71fc3bee904d8049193388246), records/facts/d4mse_own_s5.json. Made: none.

## Object (R-H1)
Arms of D4MSE.m1: batch steps d_b = −s G̃⁺[(1 − g_b) m⁻ + g_b x̂_b] with g_b one gain per tensor, A2 with the pooled gains g*_I (20 values, one per tensor, leave-one-out; bench/d4_onestep.py L1213–L1214, stepped at L1373), A3 with the coupled gains g*_{G̃,c*} solved for the common scale c*; A2s and A3s step each at its own s_b. All read on set D for targets and scale, on set A for the real loss; Φ₁ is order 1, R dropped, kernel at θ.

## Derivation
**1. The margin is not a derived threshold.** The 20 % is D4's rule, listed by D4MSE.m1 among its constants "disclosed, not derived" (L87). The theory's rule for adding a piece is Proposition 5.11: δΔ/Δ > δc/c. δc of a predictable estimator of the weighted target has no signed count (THEORY §5.11b L656: the coupled gain's own design cost is open). So neither side of 0.2 says whether the weighted target pays per flop.

**2. A2 and A3 are two points of one per-tensor family, and neither is built as its best point.** [exact for Φ₁ on a finite set of batches, gains common to the batches; the arms' own gains are leave-one-out per batch] Let u_{b,0} = G̃⁺m⁻ and u_{b,i} = G̃⁺ν_{b,i} (ν_b = x̂_b − m⁻ on tensor i, zero elsewhere; G̃⁺ block-diagonal over tensors). Then d_b(s, g) = −(z_0 u_{b,0} + Σ_i z_i u_{b,i}) with z = (s, s g_1, …, s g_n), linear in z. So mean_b Φ₁(d_b) = −βᵀz + ½ zᵀHz, β_j = mean_b x·u_{b,j}, H_{jl} = mean_b u_{b,j}ᵀG u_{b,l}, H positive semi-definite, β ∈ range(H) since x ∈ range(G). Gain vector and scale together are one linear solve, z = H⁺β (read as a gain where z_0 ≠ 0), with decrease ½βᵀH⁺β.
A2 takes g*_I per tensor, not solved jointly with s; A3 carries gains solved for c*, not for s_b,A3 (DF93 L6). The joint solve's optimum is neither arm: it is one point of the family, not either target. So the ratio 0.23 / 0.08 / 0.28 is the margin between these two target constructions, and the joint solve does not give what that margin would be at a best step.

**3. What a design needs instead.** A squared-error design that uses the weighted target does so as a labelled design choice (THEORY L419) with a predictable estimator. Its comparison with the pooled gain is then Proposition 5.11 on that design's own signed cost, with gain and scale as the design computes them. An oracle margin at D = 1024 does not enter that comparison: it bounds neither the predictable estimator's decrease nor the best weighted step.

**What is measured and stays.** A3s − A2s is positive beyond 2 SE at all four states of seed 5 (DF93; k = 500 at 2.3 SE; conditional on D, 1 seed, preliminary). This derivation does not change it.

## Answer and outcome
No further measurement of the margin is run now: no design choice depends on which side of 0.2 it lies. Whether the margin exceeds 20 % on squared error stays **[open]** (DF93 open item (1)); it is not decided in either direction, and neither gain target is closed or set as default by this task.

## Revive
- T1: a design contract proposes a predictable estimator of the weighted target on squared error. It then states its cost, and its one-step test compares it with the pooled gain at each one's own scale under Proposition 5.11, on at least two seeds.
- T2: a design contract's decision uses this oracle margin itself (for example to choose whether to build the estimator). The reading is then a comparison of the two targets' gain vectors, per-tensor g*_I against per-tensor g*_{G̃,c*}, each as its target gives it and each stepped at its own scale s_b (arms A2s, A3s), at the saved states (read in DF93) and one further seed.
- T3: D4.m1's cross-entropy arms A2s, A3s are read and order the two gains opposite to DF93 beyond 2 SE, and a design contract takes one target for both losses.

## Code (R-H1b)
No code change and no script: the three ratios are DF93's (L37); items 1–3 are algebra.

## Lookups (WORKER_GUIDE §4)
- Theory relied on: THEORY.md Theorem 4.9(5), §4.9 "Use in a design", Proposition 5.10, Proposition 5.11, §5.11b.
- Facts used: DF93, DF80, DF63.
- Assets reused: D4MSE.m1's results.json.
- Tried before: D4MSE (common scale), D4MSE.m1 (own scales).
- Stuck loop: no.

## Labels
Preliminary, single-problem; squared error; 1 seed (5); three late states of one trajectory of published SOAP; oracle quantities read on D; one step. Item 2 is a statement about Φ₁, not about the best step, R or training. No ranking of optimizers is read.
