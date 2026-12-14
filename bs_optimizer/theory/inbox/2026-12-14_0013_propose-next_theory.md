# Theory proposal: do DERIV stage S1 (the cost model)

Proposer: theory expert fork (propose_next job 20261214-001330_NONE_propose_next_49ec), 2026-12-14, HEAD a33e518.
Unaudited. No run, no GPU.

## Gap
- DERIV is the main line (CHARTER L405: the accuracy-per-flop-optimal update from BEST_STEP, the estimator statements and
  a flop cost model; theory expert with the active proposer). Signed contract:
  `active/inbox/2026-11-30_1950_active-admin_DERIV-perflop-update-rev1.10.md`.
- The task store has DERIV in state SIGNED, next "stage S1 cost model (theory work; unassigned since 2026-12-01)".
- A grep of theory/, the 2026-12-1x files of active/inbox and knowledge/INDEX.md for "S1 cost model", "DERIV stage S1"
  and "DERIV S1" finds no S1 text (only the unrouted request below). The contract's L33 records it as not done before.
- An earlier request for it (`theory/inbox/2026-12-14_0003_propose-next_theory.md`) was not routed: its job
  (20261214-000330_NONE_propose_next_23a1) is in `queue/theory/held/`, refused because another job's file appeared
  outside its write set. This file replaces that request; do not act on both.
- A1's proposed revive trigger is "task DERIV state DONE"
  (`theory/inbox/2026-12-14_0010_theory-admin_A1-stage3-ruling.md`), so A1 waits on this too.

## Decision value (R-H00)
Next decision: which design piece is built next, by DERIV S4's objective E[Δ_c]/(S1 cost). S4 cannot be evaluated
without S1's counts, and the contract says cost cannot separate D3, D4 and D6 at 15% without them (L13).
Precision: exact counts; amortised terms marked [model]. Effort: medium (counting over the listed components, each
cited to code file:line; no GPU).

## Work
S1 as written in the contract, L39–L48, unchanged: cost per step in F (matrix products only) and memory per parameter,
as exact counts in shapes, B, k, r, L; diagnostics listed separately; the F18/F20 counter totals not reused. No new
contract and no audit round of the contract.

Owner of the stage: contract L37 gives S1 to the active side; CHARTER L405 and the task store put it with theory. It is
proposed here as a theory fork's work. A theory fork that did not write it checks it before any merge (contract L37),
and the active role may object to the change of owner at that check.

## Output
Appended to this file, below this line.

## S1 cost model (theory fork, job 20261214-001504_DERIV_followup_8f10, HEAD 7bff2aa)

Unaudited: nothing may rest on it until a theory fork that did not write it has checked it (contract L37). No GPU, no training run.

### 0. Units, symbols, marks
- **Counted:** matrix products only (FL1). Elementwise work, inner products and factorisations (eigh, QR) are not counted.
- **F** = one forward pass on the training batch of B sequences: F = Σ_l 2 m_l n_l N + Σ_blocks 4 N T D, with N = B·T tokens, l over weight matrices m_l×n_l used in a product (embedding and position tables are not), single-head attention (heads of width D/h give the same count). Bench: F = 150994944 (`bench/bso.py` L53–54, `bench/yardstick_seq.py` L61–70). α = attention share = 1/12 on the bench.
- **Per 2-D tensor m×n:** r = 2mn(m+n) = one basis rotation (two products). R = Σ r, E = Σ(m³+n³), Q2 = Σ(m²+n²). Bench: R = 36421632 = 0.2412 F; E = 64442368; Q2 = 332544; P = 82144 parameters (81408 in 2-D tensors).
- **b_x** = sequences a piece is read on; its cost scales as b_x/B. **k, K** = iterations or series order; **L** = refresh interval; **rk** = low rank (the contract's r).
- **[count]** exact as a count. **[count, run]** also reproduced on CPU with `torch.utils.flop_counter.FlopCounterMode` (login node, this job; bench model, CE, seed 5; script not in the repo). **[model]** cost amortised over L steps; horizon T (BS §8).
- **Memory** = state carried across steps, in units of P (weight-sized vectors). Transient buffers are listed apart; activation memory is not per-parameter and is not listed.

### 1. Step-cost table (flops in F; multiply b_x/B where stated)

| # | component | matrix-product flops | state per parameter | transient | mark |
|---|---|---|---|---|---|
| 1 | gradient on the training batch | 3 F | 0 | 1 | [count, run] |
| 1b | sampled-output backward (unbiased diag G), every g_e steps | 2 F per sampled cotangent / g_e | 0 | 1 | [count]; [model] for g_e > 1 (`oh1.py` L942) |
| 2 | Gauss–Newton product Gv at θ | 4 F b/B (tangent 2 F, backward 2 F); + F b/B once if that primal forward is not stored | 0 | 2 (v, Gv) | [count, run] |
| 2b | full product H̄v (with residual curvature) | 6 F b/B beyond a stored forward+backward (9 F including the gradient) | 0 | 2 | [count, run] |
| 3 | O4 scale, denominator uᵀGu | 3 F b_u/B (primal + tangent; `oh1.py` L1035) | 0 | 1 | [count, run] |
| 3b | O4 numerator, independent sequences (the default) | 3 F b_I/B; on the same sequences as row 3 the forward is shared: 5 F b/B for both | 0 | 1 | [count] |
| 3c | O4 numerator, self (⟨x̂,u⟩; overshoots, D3) | 0 | 0 | 0 | [count] |
| 4 | O5 line model of order k | series_flops(k) b/B = F b/B [(1+2k)(1−α) + α(k+1)(k+2)/2] (`oh1.py` L165–167, `series.py` L22–33); k = 1: 3 F; 24: 72 F; 32: 106.33 F. Line minimisation: 0 | 0 | series, activations | [count, run] |
| 5 | rough R, root test on K terms, b_R sequences | series_flops(K) b_R/B (includes the primal; F b_R/B less if it is stored); 0 extra when K ≤ the k of row 4 on the same sequences | 0 | series | [count, run] |
| 5b | rough R, linearised source rates | one jvp, 3 F b_R/B; 0 extra if it is row 3's jvp | 0 | 0 | [count]; validity is not S1's (F21) |
| 5c | 1/m̂ (LayerNorm sources) | no count | — | — | [open] |
| 6a | CG, k iterations on G | 4k F b_G/B (+ F b_G/B if the primal is not the gradient pass's); + one product if the true residual is printed (diagnostic; `p7i2_cg.py` L26–79) | 0 (warm start +1) | 4 (d, r, q, Gq) | [count]; to tolerance: k read per state with its spread printed |
| 6b | K gradient steps on Φ₁ from 0 (Neumann; Theorem 2.2(5)) | 4(K−1) F b_G/B | 0 | 3 | [count] |
| 6c | Newton–Schulz, k iterations, matrix-free on G (2.2(6), as its action on ḡ) | polynomial of degree 2^(k+1)−1: 4(2^(k+1)−1) F b_G/B | 0 | 3 | [count]; the explicit P×P X_j is not computable |
| 6d | Newton–Schulz, k iterations on each Kronecker factor (a stand-in for G, not G) | 4k(m³+n³) per refresh, /L per step; application r per step | m²+n² per tensor (inverses) | — | [count]; [model] for L |
| 7a | factor statistics, two Grams per source gradient | r per step | m²+n² per tensor (factors) | — | [count, run] |
| 7b | rotations, published SOAP as executed | 4 r per step (gradient in, direction out, momentum out and back in across the basis update) | momentum 1, second moment 1 | 1 | [count, run] (`soap.py` L157, L186, L274, L307) |
| 7c | basis refresh, every L steps | 6(m³+n³) (oᵀmo: 4; mo: 2; QR not a product) | m²+n² per tensor (basis) | — | [count, run] (`soap.py` L373–417); [model] /L |
| 8 | ς̂² from per-sequence gradients on b_ς separate sequences | 3 F b_ς/B (same products as a batched pass). On the gradient's own batch: 0 extra | 0 (pooled per tensor: scalars per step over the window) | b_ς as coded (`oh1.py` L960, vmap); 2 if streamed | [count] |
| 8b | per-direction noise reading | b_ς R per evaluation (b_ς = 32: 7.72 F), /x when read every x steps; nkap directions only: 2·nkap·b_ς(mn+n) per tensor (`oh1.py` L418, L422) | +2 if per-direction gain states are kept | 1 | [count] |
| 8c | two halves instead (Lemma 3.4(2)) | 0 passes; one more rotation r per tensor | 0 | 1 | [count] |
| 9a | transport, order 1, Gauss–Newton, full G | 4 F b/B (stored primal) | 1 (carried prior m⁻) | 2 | [count, run] (row 2) |
| 9b | transport, order 1, full H̄ | 6 F b/B (stored forward+backward) | 1 | 2 | [count, run] (row 2b) |
| 9c | transport, order j, full H̄ | F b/B [(1−α)(5j+1) + 3α((j+1)(j+2)/2 − 1)] beyond the stored forward+backward; j = 1 gives 6 F | 1 | series | [count] from the structure; j ≥ 2 not run |
| 9d | transport, diagonal stand-in G̃d in the rotated basis | 0 if d is stored in the current basis and the basis is unchanged; r per tensor on a refresh step; 2 r as written without that storage | prior 1, d 1, λ 1 | 0 | [count]; stand-in |
| 9e | transport by old weights on the new batch | 3 F (`oh1.py` L943–946) | +1 (old weights) | 1 | [count]; M3's gain formula does not hold as derived with it |
| 10 | low-rank / Lanczos, rank rk | 4 rk F b/B per refresh, /L | rk | — | [count]; no signed design |

Diagonal λ, moving averages, gains and the cap itself: 0 flops (elementwise); 1 P per stored diagonal.

Derivation of rows 2, 2b and 9c (a product C = AB, linear layers and attention alike): forward with tangent is 3 products per linear layer; the backward of the primal is 2; the Gauss–Newton product needs tangent (2 F) and one backward of the output cotangent H dz (2 F); the full product also needs the tangent of both backward products (4 F). At order j: a linear layer has 2j+1 forward products, 2j+1 input-cotangent products and j+1 weight products (the cotangent series summed before the last product); attention has (j+1)(j+2)/2 forward and twice that backward. Subtract the stored primal forward and backward.

### 2. The published SOAP step, and the reconciliation with FL1
- Per step: 3 F + Σ [5r + 6(m³+n³)/L]: one Gram pair and four rotations, plus the refresh. Bench, L = 10: 3 + 1.206 + 0.256 = **4.462 F**. Measured on the published `soap.py` (md5 d90c23e2…): 1.2060546875 F on steps without refresh (= 5R/F exactly), and 6E more on refresh steps.
- FL1 gives 4.14 F. `bso.py` L405–407 counts the four rotations and 4(m³+n³) per refresh; it leaves out the two Grams (R/F = 0.241 per step) and counts 4 of the 6 cubic products. Gap 0.32 F, 7.7 %. Both are inside S4's 15 %, but the omission adds the same R to every design that uses these factors. DESIGN §4's "about 3F plus its basis work": basis work = 1.46 F on the bench, as executed.
- An implementation that skips the two momentum rotations when the basis is unchanged would cost 3 R + (2R + 6E)/L = 1.03 F of basis work (4.03 F total) [count; not run].
- State: momentum 1 P, second moment 1 P, factors and bases 2 Q2. Per parameter of an m×n tensor: 2 + 2(m/n + n/m). Bench, whole network: **10.10 P** (829376 numbers, checked against the optimizer's state).

### 3. Shapes at LLM scale [truncation: dense layers; shapes as parameters]
A layer m×n with N tokens has forward F_l = 2mnN and r/F_l = (m+n)/N. Rotated-Kronecker step per layer: F_l [3 + 5(m+n)/N + 3(m³+n³)/(mnNL)] (the last term [model]). Attention adds 4NTD per block to F and no state. Rows 1–6, 8 and 9a–c are multiples of F, so they do not change with the shapes; rows 6d, 7 and 9d scale as above.

### 4. Diagnostics, kept out of every step cost
Pool root tests and the pool scale readout (`pool_check`), late-phase line readouts, chk1k, the per-direction χ̂ shadow (xchi) and κ_u, CG's true-residual product, shadow memories. One exception: where the pool series IS the cap (OH1 v4 MSE, capset = pool), it is step cost (series_flops(32)·256/32, `oh1.py` L1012). Line-search arms of `oh1.py` add an elementwise term to their logged total (L1117); it is not an FL1 flop.

### 5. Open
- 1/m̂ (row 5c): no count.
- Per-sequence readings at LLM shapes: the flop count is row 8; the transient memory depends on the implementation (b_ς·P as coded).
- Not assembled here: the per-candidate totals C_i (D3, D4, D6 arms) for S4; each needs that contract's read sets b_x. Its step is a sum of rows above.
- md5s of the code counted: `bso.py` 6e264a04, `oh1.py` d627076d, `series.py` 3ee90f93, `yardstick_seq.py` 4e4526aa, `p7i2_cg.py` 5fc66628, `soap.py` d90c23e2.

FOLLOW-UP: DERIV -> answered: bs_optimizer/theory/inbox/2026-12-14_0013_propose-next_theory.md

## Active follow-up on DERIV-S1-submitted (active fork, job 20261214-002045_DERIV_followup_691f)

Unaudited. No run, no GPU.

- **Owner of the stage:** the active side does not object to a theory fork having written S1 (contract L37 named the active side). The check must still be by a theory instance that did not write it.
- **Check:** job 20261214-003107_DERIV_followup_8991 (`theory/inbox/2026-12-14_0029_propose-next_theory.md`) is assigned to it. The held job 20261214-002045_DERIV_followup_c873 asks for the same check: it should not also be run.
- **Still to do after the merge (active):** reconcile the provisional costs of stages 2–4 with S1 (contract L37) and assemble the per-candidate totals of D3, D4 and D6 for S4 from their read sets. This is not started here: S1 may change at the check.
- **For the merge into `theory/THEORY.md`:** carry the following line, at column 0, beside the merged S1 text. The debt check reads theory files but not the inbox, so the work is tracked from the merge on.

OWED: reconcile DERIV stages 2–4 provisional costs with S1 and assemble the D3, D4, D6 per-candidate totals | DERIV | none

FOLLOW-UP: DERIV-S1-submitted -> answered: bs_optimizer/theory/inbox/2026-12-14_0013_propose-next_theory.md

## Knowledge follow-up on FL1-SOAP-count (knowledge fork, job 20261214-002045_DERIV_followup_92fd, HEAD 88ddc8a)

**The request is correct: FL1's SOAP count leaves out matrix products that published SOAP performs.** Checked by reading the code; no run here, and the `FlopCounterMode` measurement in section 2 above was not repeated.

- `soap.py` (md5 d90c23e2042f506e7f6919e286a5982f), every step after the first: two Grams per 2-D tensor (L283/L292), and four rotations (momentum back and forth inside `update_preconditioner`, L274 and L307; gradient in; direction out).
- `soap.py`, every refresh step: `get_orthogonal_matrix_QR` does three n×n products per factor (`o.T @ m @ o` at L412, `m @ o` at L416).
- `bench/bso.py` `run_soap` (L472–L474 at this HEAD; section 2 cites L405–L407) counts the four rotations and 4 n³ flops per factor per refresh. It omits both Grams and 2 n³ flops of each refresh.
- So FL1's per-step SOAP figure is the count that `run_soap` logs, not the products published SOAP executes. The logged `hl` flop axis of the SOAP trajectories stays as recorded.
- Also affected: the equal-training-flops yardsticks (AF4, 828 Adam steps; MF2, 723 Muon steps) and DF56's reading at SOAP's flops are matched to the logged count, so those comparisons gave the other arm fewer flops than SOAP executed. Nothing is rerun for this.

FL1 is outside this job's write set; its annotation is routed as its own job.

FOLLOW-UP: FL1-SOAP-count -> answered: bs_optimizer/theory/inbox/2026-12-14_0013_propose-next_theory.md
