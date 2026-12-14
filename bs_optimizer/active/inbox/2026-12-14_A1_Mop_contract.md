# A1 M-op contract (rev 2): one-step value per flop of each operator class beside SOAP's preconditioner (AUTHOR active, dispatcher fork, job 20261214-012955_A1_followup_a532, HEAD 67e1557, 2026-12-14; rev 2: the test's cost is all-in, item A1-Mop-cap-cost, job 20261214-015951_A1_followup_27ed, HEAD 79a4860)

**Why question:** at common saved CE states, how much one-step real-loss decrease does each operator class give against its cost, compared with SOAP's preconditioner?

**Restatement.** Goal: the highest accuracy per flop, no bar (charter §1). This is the operator part of A1 stage 3, the row "M-op" of DERIV rev 1.10 ("Measurements DERIV needs, named"). It is one step at single states, order 1 directions, CE only, 1 seed: preliminary. It says nothing about more than one step (THEORY §8 Scope).

**Parent:** `theory/inbox/2026-12-14_A1_stage3_ruling.md` (unaudited; DERIV S2/S4 and S5COMMON do not cover this part). F20 is a stage-3 split with stand-in corners.

## Decision (R-H00; first, owner 2026-11-28)
- **Next decision it changes:** whether DERIV's next design piece is an operator piece (which class) or one of the memory and scale pieces (charter §3 stage 4: neither direction is dropped without the owner).
- **Precision needed:** the sign of each class's marginal test against SOAP (THEORY Proposition 5.11), settled by the paired rule below. No relative precision on the size of the decrease is asked.
- **Expected effort:** medium, because the bench has the projector, the forms, the line search and the SOAP readout code, but the diagonal, Kronecker-GN and NS-k builds are new and need a code audit.
- **Stop condition:** the per-state table (class, k, operator cost, ΔL_F per step and per flop, Δ* terms, residuals, cap-set counts) and the outcome of each pre-registered comparison. A settled or unresolved outcome both end the task. No second round, state or seed is added without a new decision.

## Needed? (R-H0; answered by the proposer before the task is sent to audit)
- **R-H0a, theory per quantity.** Given: the identity −Φ₁ = D₁ − I − O − X with M = P̃GP̃ (Proposition 5.3); the noisy value Δ* at the predictable scale (Proposition 5.10); the marginal test (Proposition 5.11); the matrix-product costs (5.11a, 5.11b); the exact forms of G⁺ (Theorem 2.2); the projection rule (§2.8). Not given: the decrease side per structure class (5.11a, "[open, measured at states]"; §9 row O3-a).
- **R-H0b, knowledge per quantity.** Decrease per class at common states: not measured. F20's corner c is not a solve of the Gauss–Newton system (CG residual and null(G) part, F20). F22 gives cos(m, g_D), not an operator value. S5COMMON changes scale, gain and transport only.
- **R-H0b, products.**
  - states k = 150, 300, 500, 550 with SOAP's state after call k (θ, exp_avg, exp_avg_sq, Q, step): reused: `$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/` (DF8), by the md5s under Protocol;
  - F20's θ₁₅₀, θ₅₀₀, d_SOAP pins and saved corner tensors: reused: ASSETS rows for `bso_A1s3_r1/`;
  - exact-null projector, forward-mode forms, power iteration, line search, root test: reused: `bench/a1late.py` `make_project`, `bench/d1_scale.py` `forms`, `bench/p7i2_cg.py` `power_lmax`, `bench/stepgap.py` `line` and `cg`, `bench/a1s1b_red.py` `rho_of`;
  - per-class directions, scales and readings: made, because no record holds them.
- **R-H0c:** C10 (closed, owner-rejected: certifying the exact edge of R for the reference step) is not reopened: no reference step is built, and the rough root test is the cap. OH4 (on hold) is not settled by the diagonal arm here. D1 (two operator reference points, on block μ against each optimizer's own memory) and P7i2 (lag of a lagged solve) are different quantities.
- **So the task is:** a measurement.

## Protocol (fixed before any reading)
- **States: reused, not replayed.** md5: k=150 5cdec3c8e22cdb2cd93a933d38d86dd5, k=300 ce8098602bb46a914919a7dd4d81d90f, k=500 e5fc3049803e01c81a104c6176cd5674, k=550 2458422d398713503f5bdca2caeb74a1. Stop on mismatch. At k = 150 and 500 the d_SOAP of F20 is reproduced first (same check as S5COMMON's replay).
- **Sequence sets.** Scored batches b: seeds 41000–41007 (8 batches of 32). Scoring set F: 2048, seed 31002. Scale set A: the first 256 of seed 31021. Cap set: D's first 32, seed 31001. Calibration batches: seeds 41008–41015. Operator set O: 32 fresh sequences, seed 31047 (a seed no record here uses; same size as a training batch). Overlaps among all sets and with the training pool are printed; any overlap stops the run. TF32 off for readout sets and all measurements (KG2); the pool hash for the overlap check at TF32 on (md5 718b0b1ba5c9ac500396aa6699f3d693, S5COMMON rev 1.4). Operators and solves in float64 (DF58).
- **One common gradient estimate.** ĝ_b = P_range(m_b), where m_b is SOAP's first moment after reading batch b (S5COMMON D3's m: Q exp_avg′ Qᵀ/(1 − β₁ᵗ)) and P_range removes the known exact null directions (§2.8; `make_project`, 6 rounds [truncation], CE only). Every class, SOAP included, gets this same ĝ_b, and the projection is applied before any G-pseudo-inverse solve. ‖ĝ_b − m_b‖/‖m_b‖ is printed. The null space of the operator set's own G (32 sequences) is larger than the known directions; CG and NS residuals show it, and no further projection is made.
- **Operator classes,** u = P̃ĝ_b, each P̃ predictable (built from the state and set O, never from batch b):
  1. **SOAP (reference):** P̃ĝ = Q((QᵀĝQ) ⊘ (√v + ε))Qᵀ with Q and v as saved after call k (bias-corrected as in `soap.py`). Record only, outside the comparisons: SOAP as executed (v includes reading b).
  2. **Diagonal:** (diag Ĝ_O + δ)⁻¹ in the parameter basis; diag Ĝ_O from sampled-output backward, one sampled cotangent per sequence. δ = 1e-4 × the per-tensor mean of diag Ĝ_O [design constant]; a reading at 1e-6 is printed as a record.
  3. **Kronecker GN:** per weight matrix, Ĝ_μ ≈ A_μ ⊗ B_μ from the same sampled backward on O, u_μ = (B_μ + δ_B)⁻¹ ĝ_μ (A_μ + δ_A)⁻¹, δ = 1e-4 × the factor's mean eigenvalue [design constant]; non-matrix tensors use class 2.
  4. **NS-k,** k ∈ {1, 2, 3}: Theorem 2.2(6) as its action on ĝ_b, matrix-free on G_O, α = 1/λ̂_max² with λ̂_max from 30 power iterations (λ̂_max is a lower bound; α < 2/λ_max² is checked by a further 30 and printed). Degree 2^{k+1} − 1.
  5. **CG-k,** k ∈ {1, 4, 16, 64}: CG on G_O u = ĝ_b from 0, no damping, snapshots of one run. Printed per batch: iteration count reached, recursive relative residual at each k, true relative residual at the last, and any stop at qᵀG_Oq ≤ 0.
- **One scale and cap rule, every class.** Per state and class one scale s_P: the argmax of the mean, over the calibration batches, of ΔL_A(−s u_b), on a log grid of 13 points. So s_P does not use batch b, F, or a reference. Per scored batch s_b = min(s_P, 0.999 ρ̂₃₂(u_b)) on the cap set; where the cap binds, the step is labelled "cap-set (estimate; may have left R)" and counts are printed per class and state. A grid-end s_P is reported as "grid end" and the grid is extended once by the same ratio. Band rule §8(c) on s_P: SE by jackknife over calibration batches, ΔL_F read at s_P and s_P ± 2SE (each capped).
- **Value per class (not cos² alone):**
  - decision: the measured ΔL_F = L_F(θ) − L_F(θ − s_b u_b);
  - beside it, the noisy value Δ* of Proposition 5.10: numerator the calibration-batch mean of g_A·u_b, denominator the mean of u_bᵀG_A u_b (forward-mode forms on A), printed with the denominator split into the part of the mean step and the between-batch part (the noise weight);
  - record only: Δ₁ per step, and at k = 150 and 500 cos²_G against F20's saved corner d tensor [truncation: CG 250 on D; not a reference step].
- **Cost per step, the test's cost: all-in** (flops in F, matrix products only, 5.11b; THEORY §5.14 (a)-(b): C_i is the whole step cost, cap included). C_P = c_P + c_R. c_P = 3 F (gradient) + the class's operator cost at refresh every step: SOAP its executed operator part (4.462 F total step less the gradient, 5.11b and FL1, fixed at code audit); diagonal 2 F per sampled cotangent; Kronecker 2 F + factor Grams + application; NS-k 4(2^{k+1} − 1) F + power iterations; CG-k 4k F; every class that reads set O also pays the primal forward on O, F (5.11b row 6a). c_R = series_flops(32) on the 32 cap sequences = 106.33 F, added to every class, SOAP included, because every class's measured step is capped by that root test. Diagnostics (the α check's second power iteration, true residuals) are not in the cost. Factorisations and inverses are not matrix products: their counts and wall time are printed, not folded in. No refresh lag or amortisation is read (that is P7i2's).
- **Derived all-in costs** (arithmetic on the line above): SOAP 4.462 + 106.33 = 110.792 F; CG-1 3 + 4 + 1 + 106.33 = 114.33 F, ratio to SOAP 114.33/110.792 = 1.03; CG-64 3 + 256 + 1 + 106.33 = 366.33 F, ratio 366.33/110.792 = 3.31. So the common cap term brings the small-k cost ratios close to 1: there the test reads almost the per-step decrease, and the verdict holds for this cap rule only.
- **Cap-free column, a record only (stand-in):** the same contrast with c_P in place of C_P is printed and labelled "stand-in: cost floor c_R = 0, not a candidate" (§5.14, Objects). It decides nothing. A cheaper certificate of the cap (Proposition 6.2) is not in hand (§6.2), so no smaller c_R is assumed.
- **Test.** For class P and batch b, sequence s: U_P(b,s) = C_SOAP ΔL_F,P(b,s) − C_P ΔL_F,SOAP(b,s), averaged over the 4 states. U_P > 0 is "P passes the marginal test against SOAP" (Proposition 5.11). Settled when |mean| exceeds t × SE, SE the two-term SE of §8(b), 7 dof, t the two-sided Student-t value at level 0.10/9 (Bonferroni over the 9 pre-registered comparisons: diagonal, Kronecker, NS-1, 2, 3, CG-1, 4, 16, 64), computed and printed by the code [convention, §8(e)]; and the sign holds at all three band points (§8(c)). Otherwise "unresolved". The same contrast without the per-flop weights (per step), the cap-free contrast and the per-state values are records. The sign of U_P orders per-flop efficiency only where both decreases are resolved positive (§5.14 (a), §8(d)); otherwise the class is reported with the two decreases and no per-flop order.

## Predictions (theory writes its own in its note; proposer's guesses, from F20 and 5.11b, not theory; restated at rev 2 on the all-in cost, before any reading)
- (i) No class settles above SOAP per flop: 55%.
- (ii) At least one CG-k or NS-k settles below SOAP per flop: 65%.
- (iii) CG-64 lowers the loss more per step than SOAP on the state average: 45%.
- (iv) CG-16 or CG-64 is cap-set on at least half of the batches at one state or more: 55%.

## Cost
- Per 4 states (estimate, F units): scale calibration 3.3e4; root tests 6.8e4; CG, NS and power iterations 2.3e4; scoring at three band points 6.1e4; forms for Δ* 8e3. Total about 2e5 F, about 3e13 flops.
- Wall: about 10 min of compute at 2.9 ms/F (OH1v4MSE_theory.md L116), 20–40 min with I/O (estimate).
- One GPU, the swarm's GPU node through `bench/runq.sh` with its GATE. No Slurm and no new allocation without the owner's yes.

## RUN PLAN
0. New `bench/mop.py` (CE only; loads states by md5; no replay; no reference solve), with `bench/run_mop.sh`. Unit checks on CPU: each class's action against a dense build on a small known G; G⁺ forms give 0 on a null vector; per-class flop counts against `FlopCounterMode`.
1. Code audit, then R-H1b theory-to-code trace.
2. CPU wrapper smoke on login05: 1 state, 1 batch, 64 F sequences, every class, k capped at 4. Pass `MOP SMOKE OK`; stop `INVESTIGATE`, `NONFINITE`.
3. `check_repro` (REPRO OK), then the run through runq. Output `$SCRATCH/hn_logs/bso_Mop/`. Pass `MOP DONE`, `MOP OK`; stop `STATE MD5 MISMATCH`, `OVERLAP`, `INVESTIGATE` (exit 8), `NONFINITE`, `PROVENANCE CHANGED`.

## Lookups
- Theory: Theorem 2.2; §2.8; Propositions 5.3, 5.10, 5.11; 5.11a, 5.11b; §8 (a)–(c), (e). Hypotheses: Proposition 5.10 needs P̃ and s predictable (P̃ from the state and O; s from calibration batches) and finite second moments; Proposition 5.11 is exact for one change against the current design only. New mathematics: none.
- Facts: F20, F22, DF8, DF11, DF58, KG2, FL1. Assets reused: the states and F20 rows above. Produced: `$SCRATCH/hn_logs/bso_Mop/` (table, per-sequence readings, directions) and one knowledge fact on Δ per class (1 seed, CE, preliminary).
- Tried before: F20 (operator effect from an unsolved corner); D1 (operator reference points, replay mismatch); P7i2 (lag). Different here: one common ĝ, projected; one predictable scale rule; real-loss value per flop.
- Departures from DERIV's M-op row, for DERIV and the auditors: no G⁺ḡ target, so cos²_G against it and the I and X terms referred to it are not printed (no new reference step); D1's six Muon states are not used (the asked states are S5COMMON's and F20's).
- Movement history: the M-op row is named as missing in DERIV rev 1.10; no earlier contract for it in this record; stuck loop: no.
