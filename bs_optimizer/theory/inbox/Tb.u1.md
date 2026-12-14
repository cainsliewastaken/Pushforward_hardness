# Tb.u1: why tuned Muon's s = 1 step passes the line optimum of the whole step and of its aux part but not of its Muon part

Drafted by the theory expert (job 20261214-022400_Tb.u1_draft_49d7). Opened by `bs_optimizer/records/facts/tb_smoke_mse.json`, difference 1. Unaudited. Child of Tb (rev 2.2, md5 8d32940bed856ac2b553a5ff10d6c772), whose full-size runs measure the shares and s_line and test no cause.

RULINGS (BEST_STEP, verbatim, the ones this task touches):
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

Muon is a reference point measured to understand a scale effect; no ranking. Every reading here is one step at one state.

## Decision (R-H00)
Next decision: whether a design's per-step scale for the non-matrix tensors is set separately from the matrices' (a two-scale step, both scales from one order-1 solve, then the line scale along the result), to be put to Proposition 5.11's marginal test, or one scale along the whole step (Theorem 2.4, the current designs) is kept.
Precision: each line optimum to a factor 1.25; the two-scale step's gain over the one-scale step to ±0.05 of the one-scale decrease.
Effort: small (one new script on tb_split's helpers, the saved Tb replay states, two runs of minutes on the login GPU; no replay, no CG).

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 2.4 gives the order-1 line optimum η* = −ḡ·u/(uᵀGu) (theory/THEORY.md L157–L158) and says η* = 1 when u is the exact step of the G̃ used, so η* read with the true G measures how wrong G̃ is along the step (L159). Neither Muon's polar operator nor the aux Adam denominator is a G̃ the theory gives, so it derives no sign or size of η* for them.
R-H0b knowledge: partly. DF65 (knowledge/facts/DF65.md L10) and DF28 (knowledge/facts/DF28.md L12) have s_line at state 150 at smoke size. No fact has the slope, the curvature, the cross-curvature between the groups, or a two-scale step. D1 (active, rev 2.7, not run) reads η* against the line optimum for Muon's whole step on CE; it does not split by group and has no MSE arm.
R-H0c closed: not_tried. No closed direction splits a step's line scale by parameter group.

## What the theory states, and the three candidate causes
Along u the loss changes at first by −a s, a = −g·u, and its curvature at s = 0 is h = uᵀHu = c + r_c: c = uᵀGu (Gauss–Newton) and r_c the residual-curvature part. So:
- s_line ≠ 1 can come from (i) GN curvature against slope, s*_GN = a/c (order 1, Theorem 2.4); (ii) residual curvature, s*_H = a/h; (iii) orders above 2 of the line (neither matches s_line).
- For d = d_μ + d_a [exact for Φ₁]: s*_GN(d) = (a_μ + a_a)/(c_μμ + 2c_μa + c_aa), and the order-1 interaction of the decreases at s = 1 is −c_μa. A positive c_μa shortens the whole step's optimum below what each part alone would give.
- Muon applies no weight decay (bench/bso.py L554–L555), so at a fixed state and optimizer state d_μ is linear in lr_M and d_a in the aux rate [exact]. A part's scale s_x is therefore the multiplier on that group's rate at this step.
The smoke numbers already suggest the real loss along d_a is not a parabola on MSE: a parabola with its optimum at DF65's s_line 0.547 and DF65's decrease there gives dec(1) ≈ 0.16, measured 0.35 (smoke sets, 1 seed). That is a reason to measure all three models, not a result.

## Method
States: k = 150 and 500 of each loss, from Tb's smoke replays `$SCRATCH/hn_logs/bso_Tb/smoke_{mse,ce}/replay` (full 600-step replays of MF3's seed 5 run, bitwise against MF3 at steps 10 and 20, usable True; results.json md5 9e87595fd3b14da50fba4a5d739c02d8 MSE, 8e64ebbcf47c9873323653e925ee56e5 CE; tensors checked by manifest). Sets as Tb: D 1024 (seed 31001, root tests), A 1024 (31021, slopes, curvatures, line selection), F 2048 (31002, scoring only), TF32 off, float64. d = θ_{k+1} − θ_k; d_μ, d_a by `bso.muon_split`.
New script `bench/tb_why.py` with wrapper `bench/run_tbu1.sh`; it imports tb_split's `mask` and `line_dir` and stepgap's `grad_on`, `Gv`, `line` unchanged:
1. On A: g_A; G_A d_μ and G_A d_a (two `stepgap.Gv` calls); H d_μ and H d_a (two exact Hessian–vector products of the A loss). From them a_x, c_xy, h_xy for x, y ∈ {μ, a}. Printed also per aux tensor: its slope a_t and its parts d_t·(G d_a)_t, d_t·(G d)_t (no extra product; they sum to a_a, c_aa and dᵀG d over the aux tensors).
2. s*_GN and s*_H for u ∈ {d, d_μ, d_a}.
3. Two-scale direction: (s_μ°, s_a°) = C⁻¹a with C the 2×2 matrix c_xy (order 1, R dropped), u2 = s_μ° d_μ + s_a° d_a.
4. Real-loss line optimum (tb_split.line_dir, unchanged: root test on D, line on A over (0, 0.999 ρ̂₃₂], scored on F, cap-set labels) for d, d_μ, d_a, u2. Also s_two = the factor found along u2, so the applied multipliers are s_two·s_x°.
5. On F, per sequence: decrease of d, d_μ, d_a at s = 1, of each at its line optimum, and of u2 at its line optimum; the paired difference W = dec(u2) − dec(d at s_line), with SE over sequences.
6. Printed: the one-step multiplier times the call's rate, s_two·s_x°·lr_x(k), beside lr_x(k), for x ∈ {μ, a}.
Code checks (a failure is a code fault; nothing is read): d_μ + d_a = d to 1e-6; symmetry d_μᵀG d_a from both Gv calls to 1e-10 relative, the same for H; uᵀGu against (1/N)|Ψu|² weighted by the loss's output Hessian (one JVP) to 1e-8; a by g_A against a central difference of the A loss to 1e-4; Φ₁'s decrease on A at (s_μ°, s_a°) ≥ at s*_GN(d) along d ≥ at s = 1 [exact].

## Reading rule, and what changes
Per loss and state, per u: "order 1" if s*_GN is within a factor 1.25 of s_line; else "residual curvature" if s*_H is; else "higher orders". A cap-set s_line is not read (E8).
Decision, per loss:
- A (two scales): mean W ≥ 0.10·dec(d at s_line) and ≥ 2 SE at both states, u2 not cap-set. Then a per-group scale is a design candidate; its cost is one more tangent in the order-1 solve, and its contract applies Proposition 5.11 with predictable (fresh-batch) slopes, which this task does not do.
- B (one scale): mean W < 0.05·dec(d at s_line) at both states. No per-group scale; Tb's (a)/(b)/(c) stands as it is.
- C: anything else, "indeterminate", recorded with the numbers.
The rate readout (item 6) is reported only: the one-step-best multiplier is not the end-loss-best rate (BEST_STEP §8), so it does not answer R8 or R11 over training; it says on which side of the one-step optimum the tuned pair sits.
Labels: 1 seed, 2 states per loss, preliminary; full information on A (oracle slopes, not predictable); one step.

## Predictions (before the run; fact-based from DF65, DF28, not theory)
Theory gives the two exact identities above and no sign or size.
- P1 (exact): the code checks pass.
- P2 (70 %): s*_GN(d) < 1 and s*_GN(d_a) < 1 < s*_GN(d_μ) at k = 150 on both losses.
- P3 (60 %): c_μa > 0 at k = 150 on both losses.
- P4 (60 %): on MSE k = 150, d_a is not "order 1" (s*_GN outside a factor 1.25 of s_line).
- P5 (55 %): outcome A on neither loss; W/dec(d at s_line) at k = 150 in [0, 0.3].

PREDICT: tbu1_mse | s1gn_d_k150 | 0.3 0.9 | Tb.u1 P2
PREDICT: tbu1_mse | s1gn_a_k150 | 0.2 0.9 | Tb.u1 P2
PREDICT: tbu1_mse | s1gn_mu_k150 | 1.0 2.5 | Tb.u1 P2
PREDICT: tbu1_mse | gain2_k150 | 0.0 0.3 | Tb.u1 P5
PREDICT: tbu1_ce | s1gn_d_k150 | 0.25 0.9 | Tb.u1 P2
PREDICT: tbu1_ce | s1gn_a_k150 | 0.25 0.9 | Tb.u1 P2
PREDICT: tbu1_ce | s1gn_mu_k150 | 1.0 2.5 | Tb.u1 P2
PREDICT: tbu1_ce | gain2_k150 | 0.0 0.3 | Tb.u1 P5

## Done means
Each run prints the code checks, then per state the table (a, c, h, s*_GN, s*_H, s_line, cap-set, class), the aux per-tensor parts, keys `s1gn_{d,a,mu}_k<k>`, `gain2_k<k>` = mean W / dec(d at s_line), and the outcome A, B or C; both results are scored and submitted as facts. Where Tb's tb_mse / tb_ce have run, their s_line values at the same states must agree with these to 1 %, or the difference is reported.

## Run and cost
1. `tbu1_mse`, 2. `tbu1_ce`: login GPU, lane 0, one after the other; about 6 minutes each at most, ≥ 4096 MiB. Per state: 4 root tests (≈ 1.65e12 flops each), 4 line searches, 4 G or H products; ≈ 1e13 flops per state, ≈ 4e13 total (estimate from tb_split's smoke projection). No allocation; no new states.

## Lookups
Theory relied on: Theorem 2.4 (L157–L162; hypotheses: uᵀGu > 0, x ∈ range(G) by Lemma 4.11), Theorem 2.6 (line model and ρ̂), §6 (cap = edge of R; ρ̂₃₂ a labelled estimate), Proposition 5.11, §8(a) (paired contrasts). No new mathematics.
Facts used: DF65, DF28 (smoke, prelim), MF3 (the rate pair). Assets reused: the two Tb smoke replay directories. Tried before: Tb (shares and s_line only), D1 (whole-step scale on CE, not run). Movement: new item from a fact difference; no stuck loop.
